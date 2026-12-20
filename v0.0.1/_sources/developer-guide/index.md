# Developer guide

## Repository boundaries

Pulserver owns sequence design, prepared IR playout, acquisition metadata,
and reconstruction orchestration. BlochSim owns magnetization algorithms;
BARTorch owns spatial encoding and reconstruction operators. This repository
owns the virtual subject, coils and field configurations, scan timing,
simulation orchestration, virtual-only native infrastructure, and console.

The initial extraction deliberately retains existing numerical code and
private upstream calls as a regression checkpoint. The final implementation
will replace these with the corresponding upstream interfaces where available,
move missing magnetization and spatial encoding primitives to their proper
owners, and remove redundant code. A C++ implementation is not itself a
reason to move virtual-only functionality into core Pulserver.

## Regression tests

The pinned Pulserver inputs include prepared-sequence fixtures and existing
numerical reference arrays. Hydrate them from the exact source checkout:

```bash
git clone https://github.com/pulserver/pulserver.git ../pulserver-baseline
git -C ../pulserver-baseline checkout 2f0587accf00eea3af28d13a38022c53c11c5d30
python scripts/prepare_baseline_fixtures.py ../pulserver-baseline
python -m pip install '.[dev]'
python -m pytest -m 'not cuda'
```

Run the CUDA cases separately on an installed compatible GPU build with
`python -m pytest -m cuda`. The inputs are copied without recomputing golden
outputs or relaxing tolerances. The fixture hydration is a temporary
extraction-stage arrangement; the final project should hold its own necessary
test assets.

Verify complex raw signal, acquisition geometry and phase, end-to-end
reconstruction and console behavior before numerical refactoring. Measure
warm and cold latency separately. A benchmark comparing external simulators
is not part of this project.

## Documentation

Install `.[doc]` and run the Sphinx command in the README. The Docs workflow
builds pull requests and publishes the main branch as `latest`; release tags
can publish `stable` and their versioned archive. The maintainer cuts releases.
