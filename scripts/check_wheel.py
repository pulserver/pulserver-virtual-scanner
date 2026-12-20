"""Exercise the installed scanner wheel, including its portable acquisition path."""

from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

import ismrmrd
import numpy as np
import pypulseqpp as pp
from pypulseqpp.sequences import gre2D_sequence

from pulserver import ir
import pulserver_virtual_scanner as virtual
from pulserver_virtual_scanner import _ext


def main():
    assert _ext.fourier.GradientTable

    with TemporaryDirectory() as directory:
        path = Path(directory)
        system = pp.Opts(B0=3.0)
        sequence = gre2D_sequence(
            system, n_x=16, n_y=8, n_acs_y=0, n_dummy=0
        )
        seq_path = path / "gre.seq"
        pp.io.write(sequence, seq_path)
        ir.convert(seq_path, system)
        phantom = virtual.Phantom([
            virtual.Ellipse((0.0, 0.0, 0.0), (0.02, 0.02), t1=1.0, t2=0.1)
        ])
        readouts = virtual.simulate(
            seq_path, phantom.tissue(2e-3, field_t=3.0), device="cpu"
        )
        assert len(readouts) == 8
        assert all(r.shape[1] == 32 and r.dtype == np.complex64 for r in readouts)
        assert np.isfinite(readouts).all()
        assert np.max(np.abs(readouts)) > 0

        raw_path = path / "raw.h5"
        assert virtual.write_series(raw_path, "wheel-scan", "wheel-design", readouts) == 8
        dataset = ismrmrd.Dataset(str(raw_path), "dataset", create_if_needed=False)
        try:
            assert dataset.number_of_acquisitions() == len(readouts)
            np.testing.assert_array_equal(dataset.read_acquisition(0).data, readouts[0])
            assert dataset.read_acquisition(7).isFlagSet(ismrmrd.ACQ_LAST_IN_MEASUREMENT)
            header = ElementTree.fromstring(dataset.read_xml_header())
            parameters = {
                entry.findtext("{*}name"): entry.findtext("{*}value")
                for entry in header.findall(".//{*}userParameterString")
            }
            assert parameters["pulserver_scan"] == "wheel-scan"
            assert parameters["pulserver_design"] == "wheel-design"
        finally:
            dataset.close()

        console = virtual.Console(
            plugins=[],
            limits="[Limits]\nB0: 3.0\nmax_grad: 40\ngrad_unit: mT/m\n"
            "max_slew: 150\nslew_unit: T/m/s\n[Limits End]\n",
            store=path / "designs",
            recon=("localhost", 9002),
        )
        assert console.field_t == 3.0 and console.local is None

    print("Native Fourier acquisition, MRD output and remote console setup passed.")


if __name__ == "__main__":
    main()
