# Development and validation

## Repository boundaries

| Repository | Responsibility |
| --- | --- |
| Pulserver | Sequence design, IR playout, acquisition metadata and reconstruction orchestration |
| BlochSim | Magnetization algorithms |
| BARTorch | Spatial encoding and reconstruction operators |
| Virtual scanner | Digital subjects, coil configuration, scan timing, simulation orchestration, virtual-only native code and console |

The first extraction preserves the existing Fourier implementation and pins compatible upstream versions to establish numerical parity. As the upstream interfaces stabilize, replace local magnetization and spatial encoding implementations with their upstream equivalents, preserving the regression tests. Native C++ code specific to virtual acquisition belongs here.

## Run tests

The pinned source tree supplies prepared-sequence fixtures and existing numerical reference arrays. Hydrate them from the exact checkout:

```bash
git clone https://github.com/pulserver/pulserver.git ../pulserver-baseline
git -C ../pulserver-baseline checkout 2f0587accf00eea3af28d13a38022c53c11c5d30
python scripts/prepare_baseline_fixtures.py ../pulserver-baseline
python -m pip install '.[dev]'
python -m pytest -m 'not cuda'
```

The hydration step copies existing regression inputs; it does not regenerate golden outputs. Run GPU cases separately on a compatible CUDA system with `python -m pytest -m cuda`. Validate complex raw signals, acquisition geometry and phase, end-to-end reconstruction and console behaviour. Measure cold and warm execution latency separately.

The {doc}`regression-tests` page lists the numerical and workflow invariants tested.

## Build the documentation

```bash
python -m pip install '.[doc]'
python -m sphinx -W --keep-going -b html -d docs/build/doctrees docs docs/build/html
```

The Docs workflow builds pull requests and publishes the main branch as `latest`; maintainer-created version tags publish `stable` and the archived release documentation. Use the same Sphinx theme and page structure as the rest of the Pulserver ecosystem. Examples should use public APIs and be runnable with the documented package versions.
