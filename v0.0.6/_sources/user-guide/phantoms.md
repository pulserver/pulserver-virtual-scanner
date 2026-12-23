# Phantoms and coils

The subject determines the spatial distribution of MR tissue properties. The coil model describes the transmit field and complex receive sensitivities. These are separate choices: a subject can move relative to coils fixed in scanner coordinates.

## Choose a phantom

The default phantom contains seven water vials with different T1 and T2 values and one fat vial. It is an inexpensive starting point for testing geometry, contrast and phase.

For a custom analytic phantom, use `--phantom phantom.json`:

```json
{
  "ellipses": [
    {"centre": [0.0, 0.0, 0.0], "semi_axes": [0.08, 0.06], "t1": 0.9, "t2": 0.07},
    {"centre": [0.02, 0.02, 0.0], "semi_axes": [0.02, 0.015], "shift_ppm": -3.45}
  ]
}
```

Positions and lengths in this file are in metres, relaxation times in seconds, and chemical shifts in ppm relative to water. See {class}`~pulserver_virtual_scanner.Ellipse` for all tissue properties.

Use `--phantom brainweb` for the anatomical BrainWeb phantom (downloaded on first use). Its tissue model includes compartment fractions, relaxation, chemical shift, susceptibility-induced off-resonance and isotropic diffusion. Choose an integer number of millimetres or a reciprocal integer subdivision of 1 mm for its sampling interval (e.g. 2, 1 or 0.5 mm).

```{note}
For susceptibility-distorted EPI, tissue sampling can be more demanding than image resolution. Coarse field sampling may introduce artificial periodic intensity variations. Check convergence with a finer sampling interval instead of interpreting them as physical artifacts.
```

## Choose receive coils

Use `--coils N` for the phantom's analytic receive sensitivities, or `--coil NAME` to select a scanner coil configuration in {obj}`~pulserver_virtual_scanner.COILS`:

| Configuration | Transmit | Receive |
| --- | --- | --- |
| `body` | Uniform body coil | Uniform single-channel coil |
| `body/head48` | Uniform body coil | 48-channel head array |
| `head8/head32` | 8-channel head coil | 32-channel head array |

The head array models approximate loop sensitivities and are useful in parallel imaging experiments. They do not model dielectric effects or certify a particular scanner coil. The {doc}`../examples/coil-fields` example visualizes the complex fields.

## Electromagnetic field maps

The interactive console can instead use field maps generated with mariepy. Specify `--fields DIR` containing the `body.npz`, `head8.npz`, `head32.npz` and `head48.npz` maps and the corresponding `body_vops.npz` and `head8_vops.npz` data. This configuration uses BrainWeb for all exams and supplies the selected transmit coil's VOP data to Pulserver's design checks. Maps must have been computed at a Larmor frequency compatible with the specified magnetic field.

See {doc}`../technical-reference/coil-fields` for field conventions and normalization.
