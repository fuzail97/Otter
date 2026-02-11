from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q121"
points = 4

@test_case(points=1, hidden=True)
def test_difference_type(difference):
    """
    Test if the variable `difference` is an integer, float, or numpy.int64.
    """
    valid_types = (int, float, np.int64)
    assert isinstance(difference, valid_types), f"Expected `difference` to be of type int, float, or numpy.int64, but got {type(difference)}"

@test_case(points=3, hidden=True)
def test_difference_value(difference):
    """
    Test if the `difference` correctly calculates the year difference between 1618 and 1648.
    """
    expected_difference = abs(1648 - 1618)
    assert abs(difference) == expected_difference, f"Expected year difference to be {expected_difference}, but got {difference}"