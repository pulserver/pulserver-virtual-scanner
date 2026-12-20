# From protocol to reconstructed image

**Learning objectives**

- Edit an acquisition protocol using Pulserver's shipped sequence plugins.
- Prepare the design, start a virtual exam and acquire data.
- Run the actual reconstruction plugin and inspect a returned DICOM image.

Use Linux or WSL for this example because it runs Pulserver's reconstruction service in-process. The analytic vial phantom requires no BrainWeb download.

## Configure the scanner

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import base64
import io

import numpy as np
import pydicom
from pulserver.protocol import UIParam, format_values, parse_listing
from pulserver_virtual_scanner import Console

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

directory = TemporaryDirectory()
console = Console(
    plugins=[], limits=limits, store=Path(directory.name),
    recon_plugins=[], device="cpu",
)
```

Empty plugin lists select the shipped sequence and reconstruction plugins. The design store is a temporary directory shared by sequence preparation and reconstruction.

## Edit and generate a design

Query `gre2d` for its protocol defaults, set a 64 × 64 matrix and generate the acquisition.

```python
reply = console.design("list", "gre2d")["reply"]
entries = parse_listing(reply[reply.index("[Protocol]"):])
values = {key: entry.value for key, entry in entries.items()}
values.update({UIParam.NX: 64, UIParam.NY: 64})
generated = console.design(
    "generate", "gre2d", format_values(values, entries)
)
assert generated["status"] == 0, generated
```

The response contains the scan and design identifiers. Pulserver resolves the protocol, checks and converts the sequence, and stores the prepared files. This is the same design interface used by a scanner console.

## Start the exam and scan

Select the vial phantom and a body coil. Use the identity prescription (axial, centred at the isocentre) and the standard `pics` reconstruction plugin.

```python
console.start_exam("vials", coil="body")
received = []
status = console.scan(
    generated["design"],
    rotation=np.eye(3),
    centre_mm=(0.0, 0.0, 0.0),
    recon="pics",
    emit=received.append,
)
assert status == 0

images = [
    pydicom.dcmread(io.BytesIO(base64.b64decode(item["dicom"])))
    for item in received if "dicom" in item
]
image = images[0].pixel_array
print(image.shape)
```

The virtual scanner generates the complex MR samples and sends them through the MRD pipeline. Pulserver enriches the data with the prepared sequence metadata and calls the reconstruction plugin. The console receives progress and DICOM messages. This noiseless single-channel example does not include a noise calibration acquisition. Display the result:

```python
import matplotlib.pyplot as plt

plt.imshow(image, cmap="gray")
plt.axis("off")
plt.show()
directory.cleanup()
```

```{figure} ../_static/first-scan.png
:alt: Reconstructed axial magnitude image of the analytic vial phantom.
:width: 75%

Image reconstructed from the simulated GRE scan.
```

To test your own plugins, pass their directories to `Console`. To run reconstruction in another process, use the `recon=("host", port)` option instead of `recon_plugins`. The {doc}`../user-guide/console` guide shows how to use the same workflow through MaRGE.
