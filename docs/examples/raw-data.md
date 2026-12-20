# Simulate and save raw data

**Learning objectives**

- Generate a small Pulseq GRE sequence and prepare its Pulserver IR.
- Sample an analytic phantom and simulate the acquired complex signals.
- Save and inspect the resulting ISMRMRD series.

This example runs on the CPU on Linux or Windows, and requires no scanner, server or phantom download.

## Prepare a sequence

The virtual scanner reads a prepared Pulserver IR cache, rather than a sequence-specific signal equation. Generate a Cartesian GRE acquisition with pypulseqpp and convert it with Pulserver.

```python
from pathlib import Path
import pypulseqpp as pp
from pypulseqpp.sequences import gre2D_sequence
from pulserver import ir

system = pp.Opts(B0=3.0)
sequence = gre2D_sequence(system, n_x=16, n_y=8, n_acs_y=0, n_dummy=0)
path = Path("gre.seq")
pp.io.write(sequence, path)
ir.convert(path, system)
```

## Sample a phantom and acquire data

Define an ellipse with T1 = 1 s and T2 = 100 ms. Positions and semi-axes are expressed in metres. The phantom is sampled at 2 mm and includes its own two analytic receive channels.

```python
import numpy as np
from pulserver_virtual_scanner import Ellipse, Phantom, simulate, write_series

phantom = Phantom([
    Ellipse((0.0, 0.0, 0.0), (0.02, 0.02), t1=1.0, t2=0.1)
], coils=2)
tissue = phantom.tissue(2e-3, field_t=3.0)
readouts = simulate(path, tissue, device="cpu")

print(len(readouts), readouts[0].shape, readouts[0].dtype)
```

The output is `8 (2, 32) complex64`: eight ADC windows, two receive channels and 32 samples per window (the sequence uses readout oversampling). Each array is in acquisition order, not an already sorted k-space grid.

## Write and inspect the series

```python
import ismrmrd

write_series("raw.h5", "gre-scan", "gre-design", readouts)
dataset = ismrmrd.Dataset("raw.h5", "dataset", create_if_needed=False)
try:
    np.testing.assert_array_equal(dataset.read_acquisition(0).data, readouts[0])
    print(dataset.number_of_acquisitions())
finally:
    dataset.close()
```

Use a new output file for each run. The scan and design identifiers in the MRD header associate the acquisitions with a prepared design. Here they are placeholders: the file contains the simulated raw samples, but is not yet a reconstruction-ready series for an actual Pulserver design store. For streaming to a real reconstruction plugin, use the stored design's identifiers as in {doc}`first-scan`.

See the {doc}`../api/acquisition` reference for geometry, motion, GIRF, noise and the scan clock.
