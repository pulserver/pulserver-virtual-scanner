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

This is the initial extraction checkpoint from Pulserver commit
[`2f0587a`](https://github.com/pulserver/pulserver/tree/2f0587accf00eea3af28d13a38022c53c11c5d30).
The code is a target for regression testing, not a released package.
The existing Fourier implementation and native kernels are preserved for
parity; consolidation of the magnetization and encoding code in their
respective upstream libraries is still pending. No new simulator engine is
being developed.

## Install from source

In a Python environment with compatible engine wheels:

```bash
python -m pip install .
pulserver-virtual-scanner scan --help
pulserver-virtual-scanner console --help
```

The source build compiles a private C++ extension. It reuses Pulserver's IR
extension rather than compiling PulSeg again. The initial dependency pins
are deliberately tied to the extraction checkpoint.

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
