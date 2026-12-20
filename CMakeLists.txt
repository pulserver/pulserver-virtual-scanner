cmake_minimum_required(VERSION 3.18)
project(pulserver_virtual_scanner LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

find_package(Python COMPONENTS Interpreter Development.Module REQUIRED)
find_package(pybind11 CONFIG REQUIRED)
find_package(Threads REQUIRED)
pybind11_add_module(_ext
    src/cpp/module.cpp
    src/cpp/fourier/bindings.cpp
    src/cpp/fourier/timeline.cpp
)
target_include_directories(_ext PRIVATE src/cpp)
target_link_libraries(_ext PRIVATE Threads::Threads)
if(CMAKE_SYSTEM_NAME STREQUAL "Linux" AND CMAKE_CXX_COMPILER_ID MATCHES "GNU")
    target_link_options(_ext PRIVATE -static-libstdc++ -static-libgcc)
endif()
install(TARGETS _ext DESTINATION pulserver_virtual_scanner)
