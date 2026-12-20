# Virtual scanner

Run and test acquisitions on digital phantoms using the production sequence design, conversion and reconstruction interfaces. The signal model is described in {doc}`../explanations/virtual-scanner`.

```{eval-rst}
.. currentmodule:: pulserver_virtual_scanner
```

Start with {doc}`First scan on the virtual scanner <../examples/first-scan>`. For operation from the command line and a browser console, see {doc}`../user-guide/virtual-scanner`.

## Console

| Object | Description |
| --- | --- |
| {obj}`~pulserver_virtual_scanner.Console` | Virtual scanner console for protocol editing, exam setup, acquisition and reconstruction. |

## Phantom

| Object | Description |
| --- | --- |
| {obj}`~pulserver_virtual_scanner.Phantom` | Digital phantom composed of ellipses, with receive sensitivities and a spatial pose. |
| {obj}`~pulserver_virtual_scanner.BrainWeb` | BrainWeb anatomical phantom with tissue relaxation and proton-density maps and susceptibility-induced off-resonance. |
| {obj}`~pulserver_virtual_scanner.Ellipse` | Elliptical tissue region with uniform MR properties. |
| {obj}`~pulserver_virtual_scanner.localizer` | Generate DICOM axial, coronal and sagittal localizers through a point directly from the phantom's proton-density ground truth, without sequence simulation. |

## Coils

| Object | Description |
| --- | --- |
| {obj}`~pulserver_virtual_scanner.Coil` | Transmit and receive coil models or field maps, including the default transmit shim and VOP data where supplied. |
| {obj}`~pulserver_virtual_scanner.COILS` | Available coil models indexed by `transmit/receive`: body transmit/receive coil, body transmit coil with 48-channel receive head array, and 8-channel parallel-transmit head coil with 32-channel receive head array. |

## Fourier engine

Positions are expressed in metres and k-space locations in 1/m, along the physical scanner axes. Chemical shifts are in ppm from water, and frequencies in Hz from the scanner's centre frequency.

| Object | Description |
| --- | --- |
| {obj}`~pulserver_virtual_scanner.simulate` | Simulate the raw data of a prepared sequence on a digital phantom. |

## Scan clock and sound

| Object | Description |
| --- | --- |
| {obj}`~pulserver_virtual_scanner.Scan` | Simulate a virtual acquisition with a scan clock and optional gradient sound. |

## Reconstruction client

| Object | Description |
| --- | --- |
| {obj}`~pulserver_virtual_scanner.write_series` | Write a simulated series in MRD format. |
| {obj}`~pulserver_virtual_scanner.send_series` | Stream a simulated series to the reconstruction proxy and receive its output. |

## Physical effects

| Object | Description |
| --- | --- |
| {obj}`~pulserver_virtual_scanner.RigidMotion` | Rigid-body motion of the subject during a virtual acquisition. |
| {obj}`~pulserver_virtual_scanner.Girf` | Gradient impulse response function on each physical axis. |
| {obj}`~pulserver_virtual_scanner.ReceiveNoise` | Correlated complex Gaussian noise in the receiver channels. |
| {obj}`~pulserver_virtual_scanner.PhysiologicalField` | Time-varying off-resonance from physiological field fluctuations. |

## Object reference

```{eval-rst}
.. autoclass:: pulserver_virtual_scanner.Console
   :members:

.. autoclass:: pulserver_virtual_scanner.Phantom
   :members:

.. autoclass:: pulserver_virtual_scanner.BrainWeb
   :members:

.. autoclass:: pulserver_virtual_scanner.Ellipse
   :members:

.. autoclass:: pulserver_virtual_scanner.Coil
   :members:

.. autoclass:: pulserver_virtual_scanner.Scan
   :members:

.. autoclass:: pulserver_virtual_scanner.RigidMotion
   :members:

.. autoclass:: pulserver_virtual_scanner.Girf
   :members:

.. autoclass:: pulserver_virtual_scanner.ReceiveNoise
   :members:

.. autoclass:: pulserver_virtual_scanner.PhysiologicalField
   :members:

.. autofunction:: pulserver_virtual_scanner.localizer

.. autofunction:: pulserver_virtual_scanner.simulate

.. autofunction:: pulserver_virtual_scanner.write_series

.. autofunction:: pulserver_virtual_scanner.send_series

.. autodata:: pulserver_virtual_scanner.COILS
   :annotation:
```
