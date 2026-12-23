# Phantoms and coils

Tissue positions are expressed in metres along the physical scanner axes. Tissue properties describe relaxation in seconds, frequency offsets in Hz and chemical shifts in ppm relative to water.

## Analytic phantoms

```{eval-rst}
.. autoclass:: pulserver_virtual_scanner.Ellipse
   :members: spectrum

.. autoclass:: pulserver_virtual_scanner.Phantom
   :members:
   :exclude-members: shifts_ppm, ellipses, coils
```

## Anatomical phantom

```{eval-rst}
.. autoclass:: pulserver_virtual_scanner.BrainWeb
   :members:
   :exclude-members: fractions, field_ppm, coils

.. autofunction:: pulserver_virtual_scanner.localizer
```

## Coil configurations

```{eval-rst}
.. autoclass:: pulserver_virtual_scanner.Coil
   :members:
   :exclude-members: transmit_channels, receive_channels, default_shim, name, transmit_model, receive_model

.. autodata:: pulserver_virtual_scanner.COILS
   :annotation:
```
