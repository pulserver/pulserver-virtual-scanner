# Pulserver Virtual Scanner

[![Virtual scanner: try it](https://img.shields.io/badge/virtual%20scanner-try%20it-ffbd28)](https://pulserver.github.io/MaRGE/)

Develop MRI sequences and reconstruction plugins without a physical scanner. Pulserver Virtual Scanner simulates acquisitions on digital phantoms from the RF and gradient waveforms of a prepared [Pulserver](https://github.com/pulserver/pulserver) design. It produces complex multichannel raw data and can send them directly to the same reconstruction pipeline used for physical acquisitions.

## Get started

On Linux or Windows, with Python 3.10–3.14:

```bash
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install pulserver-virtual-scanner
```

- [Simulate a Pulseq sequence and save raw data](https://pulserver.github.io/pulserver-virtual-scanner/latest/examples/raw-data.html).
- [Run a complete virtual acquisition and reconstruction](https://pulserver.github.io/pulserver-virtual-scanner/latest/examples/first-scan.html).
- [Connect the MaRGE scanner console](https://pulserver.github.io/pulserver-virtual-scanner/latest/user-guide/console.html).

Local reconstruction and the integrated console require Linux or WSL; the Python simulation and MRD client also run on Windows. The CPU installation is sufficient for the examples. GPU execution depends on compatible CUDA installations of the numerical libraries; its regression validation is still pending.

## How it works

The virtual scanner uses Pulserver for sequence design, conversion and raw-data enrichment, [BlochSim](https://github.com/pulserver/blochsim) for magnetization evolution, and [BARTorch](https://github.com/pulserver/bartorch) for Fourier encoding. It also provides analytic and BrainWeb phantoms, transmit and receive coil models, acquisition timing, and a WebSocket interface for [MaRGE](https://github.com/pulserver/MaRGE).

The Fourier engine delegates temporal subspace fitting and intra-readout modulation to BlochSim. Compatible versions of the upstream packages are pinned because the packed EPG station integration still uses release-specific internal interfaces. The simulator is intended for research and development, not as evidence of scanner safety, hardware compatibility or clinical validation.

[Documentation](https://pulserver.github.io/pulserver-virtual-scanner/) · [Issues](https://github.com/pulserver/pulserver-virtual-scanner/issues) · [License](LICENSE)
