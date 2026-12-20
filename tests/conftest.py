"""Fixtures specific to virtual-acquisition testing."""

import pytest


def _unusable_cuda():
    from pulserver._devices import SIMULATION, unusable_cuda

    return unusable_cuda(SIMULATION)


@pytest.fixture(
    params=[
        "cpu",
        pytest.param("cuda", marks=[
            pytest.mark.cuda,
            pytest.mark.skipif(_unusable_cuda() is not None, reason=str(_unusable_cuda())),
        ]),
    ]
)
def device(request):
    """Exercise the same simulation tests with each available device."""
    return request.param
