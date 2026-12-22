"""Refuse CUDA at the independent scanner's CLI if its simulation cannot run there."""

import argparse

import bartorch
import blochsim
import pytest
import torch
from pulserver import _devices
from pulserver_virtual_scanner._command import check_device


def test_the_scan_command_refuses_a_device_it_cannot_simulate_on(monkeypatch, capsys):
    """Report the missing CUDA kernel package, not an opaque runtime error."""
    monkeypatch.setattr(torch.cuda, "is_available", lambda: True)
    monkeypatch.setattr(torch.version, "cuda", "12.6")
    monkeypatch.setattr(blochsim, "cuda_available", lambda: False)
    monkeypatch.setattr(bartorch, "cuda_available", lambda: True)
    monkeypatch.setattr(_devices, "_bartorch_transform_on_device", lambda: None)
    _devices.unusable_cuda.cache_clear()
    try:
        with pytest.raises(SystemExit) as exited:
            check_device(
                argparse.ArgumentParser(prog="pulserver-virtual-scanner scan"), "cuda"
            )
        assert exited.value.code == 2
        assert "blochsim[cu12]" in capsys.readouterr().err
    finally:
        _devices.unusable_cuda.cache_clear()
