from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q31"
points = 4

@test_case(points=1, hidden=True)
def test_q31_type(full_stats):
    """
    Test if full_stats is a numpy array.
    """
    assert isinstance(full_stats, np.ndarray), f"Expected full_stats to be a numpy array, but got {type(full_stats)}"

@test_case(points=3, hidden=True)
def test_q31_values(full_stats):
    """
    Test if full_stats is approximately equal to the expected values.
    """
    expected_values = np.array([2.65365854e+01, 4.26977577e+06])
    assert full_stats.shape == (2,), f"Expected full_stats to have shape (2,), but got {full_stats.shape}"
    assert np.allclose(full_stats, expected_values, atol=1e-2), f"Expected {expected_values}, but got {full_stats}"

