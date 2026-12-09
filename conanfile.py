from conan import ConanFile

class GeometryRecipe(ConanFile):
    name    = "bpw-geometry"
    version = "0.1.0"

    # Optional metadata
    url         = "https://github.com/Boruha/Geometry.git"
    description = "Set of functions, structures and types for mathematical operations."
    topics      = "Math", "STL-like"

    python_requires = "conan_base/1.0.0"
    python_requires_extend = "conan_base.BaseRecipe"