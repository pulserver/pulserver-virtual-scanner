# Acquisition and raw data

The acquisition functions operate on a prepared sequence and sampled tissue. All readouts are returned in acquisition order as complex arrays of shape `(coils, samples)`.

## Simulate

```{eval-rst}
.. autofunction:: pulserver_virtual_scanner.simulate
```

## Scan clock and sound

```{eval-rst}
.. autoclass:: pulserver_virtual_scanner.Scan
   :members:
   :exclude-members: duration
```

## MRD client

```{eval-rst}
.. autofunction:: pulserver_virtual_scanner.write_series

.. autofunction:: pulserver_virtual_scanner.send_series
```
