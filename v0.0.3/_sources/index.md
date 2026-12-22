# Pulserver Virtual Scanner

Pulserver Virtual Scanner simulates MRI acquisitions on digital phantoms. It lets you develop Pulseq sequences, test reconstruction plugins and operate a virtual scanner console before using scanner hardware.

[**Open the MaRGE console**](https://pulserver.github.io/MaRGE/) · {doc}`Connect to a running virtual scanner <user-guide/console>` · {doc}`Interactive scanning example <examples/marge>`

## Workflows

- **Simulate raw data.** Generate complex, multichannel MR signals from the RF and gradient waveforms of a prepared acquisition. Save the raw data as ISMRMRD, or stream them to a reconstruction proxy.
- **Test a complete acquisition.** Use Pulserver's actual sequence design and reconstruction plugins, including the geometry and acquisition metadata exchanged with a physical scanner.
- **Scan interactively.** Prescribe scans and edit protocols in MaRGE, with a digital subject, coil selection, localizer, scan clock and reconstructed images.

```{figure} _static/workflow.png
:alt: Pulseq design is converted by Pulserver to IR. The virtual scanner simulates raw data from the IR and a digital phantom. Pulserver enriches the MRD and reconstructs images.
:width: 100%

The virtual scanner replaces the hardware acquisition stage; sequence preparation and reconstruction are shared with Pulserver.
```

## Getting started

Install the package following the {doc}`installation guide <user-guide/install>`. The {doc}`examples/raw-data` example demonstrates a stand-alone Python simulation, and {doc}`examples/first-scan` walks through the complete design-to-image workflow.

```{figure} _static/first-scan.png
:alt: Magnitude image reconstructed from simulated GRE raw data of the vial phantom.
:width: 70%

A virtual GRE acquisition reconstructed using the standard Pulserver reconstruction plugin.
```

## Documentation

| Section | Contents |
| --- | --- |
| {doc}`user-guide/index` | Installation, headless scans and the interactive console. |
| {doc}`examples/index` | Reproducible virtual acquisitions and coil modelling. |
| {doc}`explanations/index` | Acquisition workflow, signal model and assumptions. |
| {doc}`api/index` | Public Python classes and functions. |
| {doc}`technical-reference/index` | Numerical implementation, field maps and protocol specifications. |
| {doc}`developer-guide/index` | Repository boundaries and regression testing. |

The virtual scanner is a development tool, not a replacement for scanner safety or scientific validation on real hardware.

```{toctree}
:hidden:
:maxdepth: 2

user-guide/index
examples/index
explanations/index
api/index
technical-reference/index
developer-guide/index
```
