# Pulserver Virtual Scanner

Run a Pulserver acquisition on a digital phantom, generate complex raw data
and test the actual reconstruction workflow without access to an MRI scanner.

The virtual scanner uses the played acquisition from
[Pulserver](https://github.com/pulserver/pulserver),
[BlochSim](https://github.com/pulserver/blochsim) for spin evolution, and
[BARTorch](https://github.com/pulserver/bartorch) for spatial encoding.
It also provides an interactive console for
[MaRGE](https://github.com/pulserver/MaRGE).

## Development status

The virtual scanner is under active development. It preserves the Fourier
acquisition model extracted from Pulserver and uses BlochSim for EPG
simulation, adaptive temporal subspaces and compressed ADC evolution.
Pulserver provides the acquisition IR, prescription and reconstruction
output interfaces. BARTorch provides the spatial encoding operators.

## Install from source

In a Python environment with compatible engine wheels:

```bash
python -m pip install .
pulserver-virtual-scanner scan --help
pulserver-virtual-scanner console --help
```

The source build compiles a private C++ extension. It reuses Pulserver's IR
extension rather than compiling PulSeg again. The required upstream package
versions are specified in `pyproject.toml`.

## Documentation

The Sphinx documentation is in `docs/`. To build locally:

```bash
python -m pip install '.[doc]'
python -m sphinx -W --keep-going -b html -d docs/build/doctrees docs docs/build/html
```

See the [user guide](docs/user-guide/index.md), [examples](docs/examples/index.md),
[explanations](docs/explanations/index.md), [API reference](docs/api/index.md)
and [developer guide](docs/developer-guide/index.md).

## Scope

The virtual scanner is a development and research tool. It does not certify
physical scanner compatibility, gradient/RF safety or hardware execution.
It uses the same prepared design and reconstruction contract as Pulserver.
