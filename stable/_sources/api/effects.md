# Physical effects

These objects can be passed to the acquisition engine to model motion, gradient response, receiver noise and physiological field variation. The physical approximations are described in {doc}`../explanations/virtual-scanner`.

```{eval-rst}
.. autoclass:: pulserver_virtual_scanner.RigidMotion
   :members:
   :special-members: __call__

.. autoclass:: pulserver_virtual_scanner.Girf
   :members:

.. autoclass:: pulserver_virtual_scanner.ReceiveNoise
   :members:
   :special-members: __call__

.. autoclass:: pulserver_virtual_scanner.PhysiologicalField
   :members:
   :special-members: __call__
```
