"""Load the virtual scanner's own compiled helpers."""

from importlib import import_module


def require(attribute):
    """Return a native helper, never falling back to Pulserver's extension."""
    try:
        module = import_module("pulserver_virtual_scanner._ext")
    except ImportError as error:
        raise ImportError(
            "The virtual scanner native extension could not be loaded. "
            "Install a compatible wheel or build the package from source."
        ) from error
    return getattr(module, attribute)
