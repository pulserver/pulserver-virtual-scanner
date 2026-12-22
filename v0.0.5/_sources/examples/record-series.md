# Record a reconstruction-ready series

**Learning objectives**

- Generate a design and keep the identifiers required by Pulserver's reconstruction proxy.
- Record raw readouts and replay the acquisition without running the virtual scanner again.
- Stream readouts to a reconstruction proxy, or save the gradient sound of the acquisition.

This example uses the shipped `gre2d` protocol and a four-channel analytic phantom. It complements {doc}`raw-data`, where the MRD file is written with placeholder identifiers.

## Design and record the acquisition

Run in a new directory so that the design store and MRD file are kept together. The scanner limits are those of the virtual 3 T system in {doc}`first-scan`.

```python
from pathlib import Path

from pulserver.protocol import UIParam, format_values, parse_listing
from pulserver_virtual_scanner import Console, Ellipse, Phantom, simulate, write_series

store = Path("designs")
limits = """[Limits]
B0: 3.0
max_grad: 50
grad_unit: mT/m
max_slew: 200
slew_unit: T/m/s
rf_raster_time: 2e-6
grad_raster_time: 4e-6
adc_raster_time: 2e-6
block_duration_raster: 4e-6
[Limits End]
"""
console = Console(plugins=[], limits=limits, store=store, device="cpu")
listing = console.design("list", "gre2d")["reply"]
entries = parse_listing(listing[listing.index("[Protocol]"):])
values = {key: entry.value for key, entry in entries.items()}
values.update({UIParam.NX: 64, UIParam.NY: 64})
generated = console.design("generate", "gre2d", format_values(values, entries))
assert generated["status"] == 0, generated
scan, design = generated["scan"], generated["design"]
sequence = store / scan / design / "sequence.seq"

phantom = Phantom([
    Ellipse((0.0, 0.0, 0.0), (0.08, 0.06), t1=0.8, t2=0.08),
    Ellipse((0.03, 0.01, 0.0), (0.015, 0.015), intensity=-0.5,
            t1=0.8, t2=0.08),
], coils=4)
tissue = phantom.tissue(2e-3, field_t=3.0)
readouts = simulate(sequence, tissue, device="cpu")
print(write_series("raw.h5", scan, design, readouts), "readouts")
```

The 96 readouts comprise 32 noise-prescan ADC windows followed by 64 imaging readouts. Here the phantom is noiseless. The prepared design in `designs` is needed to enrich the MRD stream with the acquisition labels, geometry and reconstruction parameters.

## Replay the series

On Linux or WSL, run the shipped reconstruction plugin on the recorded file without invoking the simulator:

```python
import ismrmrd
import numpy as np
from pulserver.recon.handlers.pics import PicsRecon

outputs = PicsRecon().reconstruct_file("raw.h5", store=str(store))
images = [item for item in outputs if isinstance(item, ismrmrd.Image)]
print(np.squeeze(images[0].data).shape)  # (64, 64)
```

This noiseless acquisition does not supply usable noise calibration for prewhitening. The [Pulserver course on MRD and reconstruction](https://pulserver.github.io/pulserver/latest/generated/gallery/01-course/06_reconstruction_plugin.html) develops the enrichment and reconstruction hooks. Keep the `raw.h5` file and its design store for offline experiments.

## Stream to a running proxy

The same `readouts` can be streamed to a proxy configured with access to the `designs` directory. For example, with a proxy on port 9002 serving the `pics` reconstruction plugin:

```python
from pulserver_virtual_scanner import send_series

outputs = send_series(
    ("127.0.0.1", 9002), scan, design, readouts,
    config='{"parameters": {"config": "pics"}}',
)
```

For an oblique or off-centre prescription, use the same physical rotation and centre in design generation, simulation, and the MRD client. The simulator centre is supplied in metres, while the client's `position_mm` is in millimetres. See {doc}`../user-guide/virtual-scanner` and the [Pulserver proxy reference](https://pulserver.github.io/pulserver/latest/technical-reference/reconstruction-proxy.html) for the service setup.

## Save the gradient sound

A {class}`~pulserver_virtual_scanner.Scan` can release readouts in spans with gradient sound. To record the audio of the prepared sequence as a stereo 16-bit WAV file:

```python
import wave
import numpy as np
from pulserver_virtual_scanner import Scan

virtual_scan = Scan(sequence, tissue, device="cpu")
sample_rate = 44100
with wave.open("scan.wav", "wb") as audio:
    audio.setnchannels(2)
    audio.setsampwidth(2)
    audio.setframerate(sample_rate)
    for chunk in virtual_scan.chunks(sample_rate=sample_rate):
        audio.writeframes(np.round(32767 * chunk.sound.T).astype("<i2").tobytes())
```

This writes audio as quickly as the scan can be simulated. To release spans at the nominal scanner rate, use `chunks(speed=1.0, sample_rate=sample_rate)`. The gradient sound convention and scheduling are described in {doc}`../technical-reference/scan-clock`.

## Anatomical phantoms and physiological field changes

The {class}`~pulserver_virtual_scanner.BrainWeb` phantom provides an alternative to the analytic phantom, with anatomical tissue distributions and in vivo relaxation parameters. It downloads the brain on first use. A {class}`~pulserver_virtual_scanner.PhysiologicalField` represents a spatially uniform, time-varying frequency offset as a sum of sinusoids:

```python
from pulserver_virtual_scanner import BrainWeb, PhysiologicalField

brain = BrainWeb(coils=2)
print(brain.coils, brain.susceptibility)  # 2 True
field = PhysiologicalField([1.5, 0.5], [4.0, 1.0], phases_rad=[0.0, 0.0])
print(round(float(field(1.0)), 3))  # 1.5 Hz
perturbed = simulate(sequence, tissue, device="cpu", physiology=field)
```

The last call applies the field model to the original analytic tissue. Field changes during the scan can produce shot-dependent image displacements, especially in EPI. See {doc}`../api/effects` for how to supply a field model to the simulation.
