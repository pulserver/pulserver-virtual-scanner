# First virtual acquisition

**Learning objectives**

- Generate a prepared acquisition using Pulserver's shipped sequence plugins.
- Acquire simulated raw data and run the actual reconstruction plugin.
- Inspect the result without involving a physical scanner.

This example uses an analytic vial phantom, so no BrainWeb download is needed.
It uses Pulserver's local reconstruction runtime and requires Linux or WSL.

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

with TemporaryDirectory() as directory:
    console = Console(
        plugins=[], limits=limits, store=Path(directory),
        recon_plugins=[], device="cpu",
    )
    reply = console.design("list", "gre2d")["reply"]
    entries = parse_listing(reply[reply.index("[Protocol]"):])
    values = {key: entry.value for key, entry in entries.items()}
    values.update({UIParam.NX: 32, UIParam.NY: 32})
    generated = console.design("generate", "gre2d",
                               format_values(values, entries))
    assert generated["status"] == 0, generated
    console.start_exam("vials", coil="body")
    received = []
    status = console.scan(
        generated["design"], rotation=np.eye(3),
        centre_mm=(0., 0., 0.), recon="pics", emit=received.append,
    )
    assert status == 0
    images = [pydicom.dcmread(io.BytesIO(base64.b64decode(item["dicom"])))
              for item in received if "dicom" in item]
    print(images[0].pixel_array.shape)
```

Sequence preparation, MRD enrichment and reconstruction are provided by
Pulserver. The virtual scanner replaces the hardware acquisition. For the
underlying signal model, see {doc}`../explanations/virtual-scanner`.
