from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q31"
points = 4


@test_case(points=1, hidden=True)
def test_q31_type(some_functions):
    """
    Test if some_functions is an array.
    """
    assert isinstance(some_functions, np.ndarray), "Expected some_functions to be a numpy array."

@test_case(points=1, hidden=True)
def test_q31_length(some_functions):
    """
    Test if some_functions contains exactly three elements.
    """
    assert len(some_functions) == 3, f"Expected 3 functions, but got {len(some_functions)}"

@test_case(points=2, hidden=True)
def test_q31_callable(some_functions):
    """
    Test if all elements in some_functions are callable functions.
    """
    assert all(callable(func) for func in some_functions), "All elements in some_functions should be callable functions."