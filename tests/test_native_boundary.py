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


def test_portable_acquisition_without_posix_file_locking():
    """Import and use the client and Fourier engine without the server's fcntl."""
    import subprocess
    import sys
    from pathlib import Path

    smoke = Path(__file__).resolve().parents[1] / "scripts" / "check_wheel.py"
    subprocess.run(
        [
            sys.executable,
            "-c",
            """
import importlib.abc
import runpy
import sys

class NoFcntl(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname == "fcntl":
            raise ModuleNotFoundError("No module named 'fcntl'", name="fcntl")

sys.meta_path.insert(0, NoFcntl())
runpy.run_path(sys.argv[1], run_name="__main__")
""",
            str(smoke),
        ],
        check=True,
    )
