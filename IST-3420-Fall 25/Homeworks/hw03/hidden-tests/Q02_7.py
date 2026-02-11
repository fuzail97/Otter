from otter.test_files import test_case
import numpy as np
from datascience import *
import math          

OK_FORMAT = False
name   = "q02_7"
points = 5          

# -------------------------------------------------
# 1) Structural test
# -------------------------------------------------
@test_case(points=2.5, hidden=True)
def test_q02_7_shape(arr_int):
    """
    • arr_int must be a NumPy ndarray  
    • It must have shape (6, 4) after reshape
    """
    assert isinstance(arr_int, np.ndarray), \
        f"Expected numpy.ndarray, got {type(arr_int)}."

    expected_shape = (6, 4)
    assert arr_int.shape == expected_shape, \
        f"Expected shape {expected_shape}, got {arr_int.shape}."

# -------------------------------------------------
# 2) Content sanity test
# -------------------------------------------------
@test_case(points=2.5, hidden=True)
def test_q02_7_values(arr_int):
    """
    The reshaped matrix should still contain the same 24
    integers (1–100) produced in Q02_6.

    We check:
    • integer dtype  
    • all values between 1 and 100 inclusive  
    • total element count is still 24
    """
    # dtype.kind 'i' = signed int, 'u' = unsigned int
    assert arr_int.dtype.kind in {"i", "u"}, \
        f"Expected integer dtype, got {arr_int.dtype}."

    assert arr_int.size == 24, \
        f"Expected 24 elements, but size == {arr_int.size}."

    if not np.all(arr_int >= 1):
        raise AssertionError(f"Found values below 1 (min={arr_int.min()}).")

    if not np.all(arr_int <= 100):
        raise AssertionError(f"Found values above 100 (max={arr_int.max()}).")
