"""Check that the extracted package does not use the core Fourier extension."""

from pulserver_virtual_scanner import _ext
from pulserver_virtual_scanner._native import require


def test_virtual_native_module_owns_fourier_helpers():
    assert require("fourier") is _ext.fourier
    assert _ext.fourier.__name__ == "pulserver_virtual_scanner._ext.fourier"
    assert _ext.fourier.GradientTable


def test_virtual_and_core_extensions_can_coexist():
    # The checkpoint's core wheel still registers its original GradientTable.
    # Exercise both import orders in fresh Python processes.
    import subprocess
    import sys

    for order in ('import pulserver._ext; import pulserver_virtual_scanner._ext',
                  'import pulserver_virtual_scanner._ext; import pulserver._ext'):
        subprocess.run([sys.executable, '-c', order], check=True)
