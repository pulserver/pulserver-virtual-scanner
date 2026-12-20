# Pulserver Virtual Scanner

Test MRI sequences through the same design and reconstruction pipeline used on
the scanner, without scanner access. The virtual scanner plays a prepared
Pulserver acquisition and produces complex multichannel MR raw data from a
digital phantom.

- **Headless scans:** test sequence design and reconstruction in automated loops.
- **Interactive scans:** run an exam, edit a protocol and acquire images through MaRGE.
- **Scientific testing:** inspect how timing, off-resonance, coils, motion and other
  supported physical effects influence the raw data.

The initial extraction preserves the existing Fourier workflow for
regression testing. It is not a scanner safety or hardware compatibility
verification tool.

## Documentation

| Section | Contents |
| --- | --- |
| {doc}`user-guide/index` | Installation and operation. |
| {doc}`examples/index` | A complete virtual acquisition and reconstruction. |
| {doc}`explanations/index` | Physical signal model and assumptions. |
| {doc}`api/index` | Python interfaces. |
| {doc}`technical-reference/index` | Numerical implementation and console protocol. |
| {doc}`developer-guide/index` | Ownership, development and validation. |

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
