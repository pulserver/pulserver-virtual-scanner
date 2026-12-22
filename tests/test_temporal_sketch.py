"""Regression for tissue coverage in the Fourier station's bounded sketch."""

import numpy as np
import pypulseqpp as pp
import torch
from pulserver import ir
from pulserver_virtual_scanner import _fourier
from pulserver_virtual_scanner._tissue import Tissue


def test_temporal_sketch_includes_all_contributing_atoms_that_fit(device):
    carried = torch.tensor([1.0, 0.0, 0.1, 0.0, 0.02, 0.0], device=device)
    chosen = _fourier._sample_atoms(carried, sketched=1, batch=3)
    assert chosen.cpu().tolist() == [0, 2, 4]


def test_temporal_sketch_preserves_two_relaxation_classes(
    tmp_path, device, monkeypatch
):
    # All samples are at k=0. Each holds a sum of two freely decaying
    # transverse magnetizations, with a different T2 for each tissue.
    system = pp.Opts(B0=3.0)
    seq = pp.Sequence(system)
    seq.add_block(pp.make_block_pulse(np.pi / 2, duration=2e-4, system=system))
    for _ in range(8):
        seq.add_block(pp.make_delay(20e-3))
        seq.add_block(pp.make_adc(1, duration=20e-6, system=system))
    path = tmp_path / "fid.seq"
    seq.write(str(path))
    ir.convert(path, system)

    phantom = Tissue(
        positions=np.array([[0.0, 0.0, 0.0], [0.001, 0.0, 0.0]]),
        density=np.ones(2),
        t1=np.ones(2),
        t2=np.array([0.025, 0.25]),
        t2_prime=np.full(2, np.inf),
        frequency=np.zeros(2),
        spacing=1e-3,
        axes=np.eye(3)[:2],
        transmit=None,
        receive=lambda _: None,
        coils=1,
    )
    reference = _fourier.FourierPlayer(path, phantom, device=device)
    all_samples = np.stack(list(reference.readouts(0, reference.blocks))).ravel()
    readouts = reference._timeline.readouts
    time_s = 1e-6 * (readouts.echo_us - reference._timeline.pulses.time_us[0])
    exact = np.exp(-time_s[:, None] / phantom.t2[None, :]).sum(axis=1)
    np.testing.assert_allclose(
        np.abs(all_samples) / abs(all_samples[0]), exact / exact[0], atol=0.015
    )

    # Four grid atoms (two physical and two zero-weight B1 neighbours).
    # Make the nominal sketch one atom, but allow a batch of two.
    monkeypatch.setattr(_fourier, "_SKETCH", 1)
    monkeypatch.setattr(_fourier, "_BUDGET", 8 * 8 * 2)
    player = _fourier.FourierPlayer(path, phantom, device=device)
    held = np.stack(list(player.readouts(0, player.blocks))).ravel()
    np.testing.assert_allclose(
        np.abs(held) / abs(held[0]), exact / exact[0], atol=0.015
    )
    assert np.linalg.norm(held - all_samples) / np.linalg.norm(all_samples) < 0.02
