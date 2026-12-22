"""Explicit spoiled-FID modelling, without changing coherent acquisitions."""

from types import SimpleNamespace

import numpy as np
import pypulseqpp as pp
import pytest
from pulserver import ir
from pulserver_virtual_scanner import simulate
from pulserver_virtual_scanner._fourier import _require_single_fid
from pulserver_virtual_scanner._timeline import Timeline
from pulserver_virtual_scanner._tissue import Tissue


def _train(path, *, double_adc=False):
    system = pp.Opts(B0=3.0)
    seq = pp.Sequence(system)
    flip = np.pi / 6
    read = pp.make_trapezoid("x", flat_area=16 / 0.24, flat_time=320e-6, system=system)
    adc = pp.make_adc(16, duration=320e-6, delay=read.rise_time, system=system)
    for _ in range(10):
        seq.add_block(
            pp.make_block_pulse(flip, duration=500e-6, use="excitation", system=system)
        )
        seq.add_block(read, adc)
        if double_adc:
            seq.add_block(read, adc)
        seq.add_block(pp.make_delay(12e-3))
    seq.write(str(path))
    ir.convert(path, system)
    return path, flip


def _tissue():
    return Tissue(
        positions=np.zeros((1, 3)),
        density=np.ones(1),
        t1=np.array([0.9]),
        t2=np.array([0.1]),
        t2_prime=np.array([10.0]),
        frequency=np.zeros(1),
        spacing=0.005,
        axes=np.eye(3),
        transmit=None,
        receive=lambda _: None,
        coils=1,
    )


def test_spoiled_readout_follows_longitudinal_recovery(tmp_path):
    path, flip = _train(tmp_path / "fid.seq")
    timeline = Timeline(path, ".pseg", device="cpu")
    intervals = np.diff(timeline.pulses.time_us) * 1e-6
    # A perfectly spoiled 30-degree train has only longitudinal memory.
    expected = [1.0]
    for tr in intervals:
        expected.append(1 - (1 - expected[-1] * np.cos(flip)) * np.exp(-tr / 0.9))
    raw = np.asarray(simulate(path, _tissue(), device="cpu", spoiled_readout=True))
    observed = np.abs(raw[:, 0, 0] / raw[0, 0, 0])
    np.testing.assert_allclose(observed, expected, rtol=2e-3, atol=2e-4)
    default = simulate(path, _tissue(), device="cpu")
    coherent = simulate(path, _tissue(), device="cpu", spoiled_readout=False)
    np.testing.assert_array_equal(default, coherent)
    assert np.linalg.norm(np.asarray(default) - raw) > 0.01 * np.linalg.norm(raw)


def test_spoiled_readout_rejects_multiple_readouts_per_excitation(tmp_path):
    path, _ = _train(tmp_path / "echo.seq", double_adc=True)
    with pytest.raises(ValueError, match="one direct FID per hard excitation"):
        simulate(path, _tissue(), device="cpu", spoiled_readout=True)


@pytest.mark.parametrize(
    ("use", "waveform", "pathway"),
    [(2, -1, 0), (1, 0, 0), (1, -1, 1)],
)
def test_spoiled_readout_rejects_non_fid_pathways(use, waveform, pathway):
    timeline = SimpleNamespace(
        pulses=SimpleNamespace(
            time_us=np.array([0.0]),
            use=np.array([use]),
            waveform=np.array([waveform]),
        ),
        readouts=SimpleNamespace(
            echo_us=np.array([1.0]),
            pathway=np.array([pathway]),
        ),
    )
    with pytest.raises(ValueError, match="one direct FID per hard excitation"):
        _require_single_fid(timeline)


def test_spoiled_readout_retains_sampled_preparation_train():
    from blochsim.sequence._description import EventAction, EventType, RfUse
    from pulserver_virtual_scanner._fourier import _LEVELS, _description, _Stream

    # Hard readout, FID, sampled tip-down/refocus/tip-up, hard readout, FID.
    time = np.arange(7, dtype=float) * 1000
    stream = _Stream(
        kind=np.array([1, 2, 1, 1, 1, 1, 2]),
        time_us=time,
        selector=np.array([0, -1, 0, 0, 0, 0, -1]),
        flip=np.array([0.1, 0, np.pi / 2, np.pi, np.pi / 2, 0.1, 0]),
        use=np.array(
            [
                RfUse.EXCITATION,
                0,
                RfUse.OTHER,
                RfUse.REFOCUSING,
                RfUse.OTHER,
                RfUse.EXCITATION,
                0,
            ]
        ),
        phase=np.zeros(7),
        orders=np.zeros(7, dtype=int),
        shift_us=time,
        readout=np.array([-1, 0, -1, -1, -1, -1, 1]),
        definition=np.array([0, 0, 1, 1, 1, 0, 0]),
    )
    groups = np.array([[np.argmin(np.abs(_LEVELS - 1))]])
    waveforms = ((np.ones(8, np.complex64), 1e-6),)
    default = _description(stream, groups, "cpu", waveforms)
    spoiled = _description(stream, groups, "cpu", waveforms, spoiled_readout=True)
    waits = [
        e.timestamp_us
        for e in spoiled.events
        if e.type == EventType.WAIT and e.action == EventAction.SPOIL_AFTER
    ]
    assert waits == [time[0], time[2], time[5]]
    rf = [e for e in spoiled.events if e.type == EventType.RF]
    assert rf == [e for e in default.events if e.type == EventType.RF]
