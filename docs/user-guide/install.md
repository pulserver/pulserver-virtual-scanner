# Installation

The package provides Python 3.10–3.14 wheels for x86-64 Linux and Windows. Use a fresh environment: the current package pins compatible versions of Pulserver, BlochSim, BARTorch and pypulseqpp. Installing it into an existing environment with different versions can cause dependency conflicts.

## CPU installation

```bash
python -m venv .venv
```

Activate the environment (`source .venv/bin/activate` on Linux or WSL, `.venv\Scripts\Activate.ps1` in Windows PowerShell), then install:

```bash
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install pulserver-virtual-scanner
```

Verify the installation:

```bash
python -c "from pulserver_virtual_scanner import Phantom, simulate; print(Phantom)"
```

The {doc}`../examples/raw-data` example exercises the native Fourier engine and writes an ISMRMRD file. It requires no phantom download.

## GPU execution

For GPU use, install a CUDA-enabled PyTorch build compatible with your system and GPU using the [PyTorch installation instructions](https://pytorch.org/get-started/locally/). BlochSim and BARTorch must both support the selected device. Pass `device="cuda"` in Python or `--device cuda` on the command line to request GPU execution. With no device specified, the scanner selects an available compatible device or uses the CPU. GPU regression testing is still pending for this extraction.

## Platform support

| Functionality | Linux / WSL | Native Windows |
| --- | --- | --- |
| Python raw-data simulation and ISMRMRD writing | Yes | Yes |
| MRD client for a remote reconstruction proxy | Yes | Yes |
| Integrated console with local Pulserver reconstruction | Yes | Use WSL or Linux containers |

## Source checkout

Contributors can build the package from the [repository](https://github.com/pulserver/pulserver-virtual-scanner). This compiles its own C++ extension and uses the installed Pulserver IR extension.

```bash
git clone https://github.com/pulserver/pulserver-virtual-scanner.git
cd pulserver-virtual-scanner
python -m pip install .
```

See the {doc}`../developer-guide/index` for regression tests and Sphinx documentation builds.
