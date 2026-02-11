from otter.test_files import test_case
import numpy as np
from datascience import *
import math                      

OK_FORMAT = False
name   = "q02_4"
points = 5                    


@test_case(points=2.5, hidden=True)
def test_q02_4_arr_shape(arr):
    """
    • arr must be a NumPy ndarray  
    • It must be 1-D (ndim == 1)  
    • It must contain exactly 24 elements
    """
    assert isinstance(arr, np.ndarray), \
        f"Expected numpy.ndarray, got {type(arr)}."

    assert arr.ndim == 1, \
        f"Expected a 1-D array, but ndim == {arr.ndim}."

    assert arr.size == 24, \
        f"Expected 24 elements, but size == {arr.size}."


@test_case(points=2.5, hidden=True)
def test_q02_4_arr_range(arr):
    """
    Because the numbers are random, we only verify that every
    element lies between 0 and 1, inclusive.
    """
    if arr.size == 0:
        raise AssertionError("Array is empty.")

    if not np.all(arr >= 0):
        raise AssertionError(f"Array contains values below 0 (min={arr.min():.3f}).")

    if not np.all(arr <= 1):
        raise AssertionError(f"Array contains values above 1 (max={arr.max():.3f}).")
