# Inspect the receive coil sensitivities

**Learning objectives**

- Sample a multichannel coil model in physical scanner coordinates.
- Inspect relative receive magnitude and phase.
- Attach the coil to a phantom for acquisition simulations.

The analytic head arrays provide spatially varying complex sensitivities without requiring electromagnetic field files. They are useful for controlled tests of parallel imaging.

```python
import numpy as np
import matplotlib.pyplot as plt
from pulserver_virtual_scanner import COILS, Ellipse, Phantom

coil = COILS["head8/head32"]
axis = np.linspace(-0.11, 0.11, 80)
x, y = np.meshgrid(axis, axis, indexing="xy")
points = np.column_stack((x.ravel(), y.ravel(), np.zeros(x.size)))
maps = coil.receive(points).reshape(x.shape + (coil.receive_channels,))

# Inspect the fields inside an illustrative circular head cross-section.
mask = x**2 + y**2 <= 0.085**2
channel = 4
values = (
    np.abs(maps[..., channel]),
    np.angle(maps[..., channel]),
    np.sqrt(np.sum(np.abs(maps)**2, axis=-1)),
)
titles = ("Channel 5 magnitude", "Channel 5 phase (rad)", "Array RSS")
cmaps = ("magma", "twilight", "viridis")
fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.25), layout="constrained")
for ax, data, title, cmap in zip(axes, values, titles, cmaps):
    options = {"vmin": -np.pi, "vmax": np.pi} if cmap == "twilight" else {}
    shown = ax.imshow(np.ma.masked_where(~mask, data),
                      origin="lower", extent=(-11, 11, -11, 11),
                      cmap=cmap, **options)
    ax.set(title=title, xlabel="x (cm)", ylabel="y (cm)")
    ax.set_xticks([-10, 0, 10])
    ax.set_yticks([-10, 0, 10])
    fig.colorbar(shown, ax=ax, shrink=0.73)
plt.show()
```

```{figure} ../_static/coil-fields.png
:alt: Magnitude and phase of one analytic receive channel on the isocentre plane, and root-sum-of-squares of all receive channels.
:width: 100%

Axial receive sensitivity maps sampled from the 32-channel analytic array, within an illustrative circular head cross-section. The combined receive magnitude is normalized to one at the isocentre.
```

To use this configuration for the phantom, pass the coil when sampling tissue:

```python
phantom = Phantom([
    Ellipse((0, 0, 0), (0.08, 0.06), t1=0.9, t2=0.07)
])
tissue = phantom.tissue(2e-3, field_t=3.0, coil=coil)
print(tissue.coils)
```

The output is 32. The coil supplies both the transmit field (with its default shim) and receive sensitivities. The tissue can be passed directly to {func}`~pulserver_virtual_scanner.simulate`.

For realistic electromagnetic field modes and VOP data, use the supplied-field console configuration described in {doc}`../user-guide/phantoms`. The loop-based model does not reproduce dielectric effects.
