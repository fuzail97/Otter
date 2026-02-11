from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q211"
points = 4

@test_case(points=1, hidden=True)
def test_interesting_numbers_type(interesting_numbers):
    """
    Test if `interesting_numbers` is a numpy array.
    """
    assert isinstance(interesting_numbers, np.ndarray), f"Expected type numpy.ndarray, but got {type(interesting_numbers)}"

@test_case(points=1, hidden=True)
def test_interesting_numbers_length(interesting_numbers):
    """
    Test if `interesting_numbers` contains exactly 4 elements.
    """
    assert len(interesting_numbers) == 4, f"Expected array length of 4, but got {len(interesting_numbers)}"

@test_case(points=2, hidden=True)
def test_interesting_numbers_values(interesting_numbers):
    """
    Test if `interesting_numbers` contains the correct values in the expected order.
    """
    expected_array = np.array([0, 1, -1, math.pi])
    assert np.array_equal(interesting_numbers, expected_array), f"Expected array {expected_array}, but got {interesting_numbers}"
