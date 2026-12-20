#include <pybind11/pybind11.h>
#include "fourier/bindings.hpp"

namespace py = pybind11;

PYBIND11_MODULE(_ext, module)
{
    module.doc() = "Native virtual acquisition helpers.";
    py::module_ fourier = module.def_submodule("fourier");
    bind_fourier(fourier);
}
