from otter.test_files import test_case
import numpy as np
from datascience import *
import math                      

OK_FORMAT = False
name   = "q02_5"
points = 5                   


@test_case(points=2.5, hidden=True)
def test_q02_5_shape(arr_64):
    """
    • arr_64 must be a NumPy ndarray  
    • Its shape must be exactly (6, 4)
    """
    assert isinstance(arr_64, np.ndarray), \
        f"Expected numpy.ndarray, got {type(arr_64)}."

    expected_shape = (6, 4)
    assert arr_64.shape == expected_shape, \
        f"Expected shape {expected_shape}, got {arr_64.shape}."


@test_case(points=2.5, hidden=True)
def test_q02_5_values(arr_64):
    """
    Because the source array was 24 random floats in [0, 1),
    we can only sanity-check:
    • total element count is still 24  
    • every entry remains within the interval [0, 1]
    """
    assert arr_64.size == 24, \
        f"Expected 24 elements after reshape, got {arr_64.size}."

    if not np.all(arr_64 >= 0):
        raise AssertionError(f"Array contains values below 0 (min={arr_64.min():.3f}).")

    if not np.all(arr_64 <= 1):
        raise AssertionError(f"Array contains values above 1 (max={arr_64.max():.3f}).")
