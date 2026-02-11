from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_1"
points = 15

@test_case(points=4, hidden=False)
def test_distance_signature(distance):
    """
    Test if `distance` is a function and returns a float.
    """
    assert callable(distance), "Expected `distance` to be a function"
    
    d = distance(np.array([0, 0]), np.array([1, 1]))
    assert isinstance(d, (float, np.floating)), f"Expected a float, but got {type(d)}"

@test_case(points=11, hidden=True)
def test_distance_dynamic_correctness(distance):
    """
    Test `distance` with random arrays using np.linalg.norm as the source of truth.
    Checks multiple random cases to ensure robustness.
    """
    for _ in range(10):  
        arr1 = np.random.uniform(-100, 100, 5)
        arr2 = np.random.uniform(-100, 100, 5)
        
        # Calculating the expected distance using numpy's builtin function
        expected = np.linalg.norm(arr1 - arr2)
        actual = distance(arr1, arr2)
        
        assert np.isclose(actual, expected, atol=1e-6), \
            f"Distance calculation failed on random input.\nExpected: {expected}\nGot: {actual}"