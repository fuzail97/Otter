from otter.test_files import test_case
import numpy as np
from datascience import *
import math                      

OK_FORMAT = False
name   = "q02_3"
points = 5                   


@test_case(points=2.5, hidden=True)
def test_q02_3_arr_type(arr_type):
    """
    arr_type should be the NumPy array class, one of:
    • the class object itself  (np.ndarray)
    • the type’s string repr   (“<class 'numpy.ndarray'>”)
    • another type whose __module__ == 'numpy' and __name__ == 'ndarray'
    """
    # Direct match
    if arr_type is np.ndarray:
        return

    # String representation
    if isinstance(arr_type, str) and arr_type == "<class 'numpy.ndarray'>":
        return

    # A type object from NumPy that quacks like ndarray
    if (hasattr(arr_type, "__module__") and hasattr(arr_type, "__name__")
            and arr_type.__module__ == "numpy"
            and arr_type.__name__ == "ndarray"):
        return

    raise AssertionError(f"Expected numpy.ndarray (or equivalent), got {arr_type!r}")


@test_case(points=2.5, hidden=True)
def test_q02_3_scalar_type(scalar_type):
    """
    Accept either…
    • a NumPy dtype object whose .name starts with 'int' or 'float'
    • or a string such as 'int64', 'float32', etc.
    """

    # Case A: student kept it as a string
    if isinstance(scalar_type, str):
        if scalar_type.startswith(("int", "float")):
            return
        raise AssertionError(f"Unexpected dtype string {scalar_type!r}")

    # Case B: NumPy dtype object
    if hasattr(scalar_type, "name"):
        if scalar_type.name.startswith(("int", "float")):
            return
        raise AssertionError(f"Unexpected NumPy dtype {scalar_type}")

    raise AssertionError(
        f"scalar_type should be a NumPy dtype or string, not {type(scalar_type)}"
    )
