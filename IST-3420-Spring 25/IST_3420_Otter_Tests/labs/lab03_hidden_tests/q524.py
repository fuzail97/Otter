from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q524"
points = 5

@test_case(points=1, hidden=True)
def test_q524_array_length(powers_of_2):
    """
    Test if `powers_of_2` contains 30 elements.
    """
    assert len(powers_of_2) == 30, \
        f"Expected 30 elements, but got {len(powers_of_2)}."

@test_case(points=2, hidden=True)
def test_q524_min_value(powers_of_2):
    """
    Test if the minimum value in `powers_of_2` is 1.
    """
    assert np.min(powers_of_2) == 1, \
        f"Expected minimum value 1, but got {np.min(powers_of_2)}."

@test_case(points=2, hidden=True)
def test_q524_max_value(powers_of_2):
    """
    Test if the maximum value in `powers_of_2` is 536870912.
    """
    assert np.max(powers_of_2) == 536870912, \
        f"Expected maximum value 536870912, but got {np.max(powers_of_2)}."