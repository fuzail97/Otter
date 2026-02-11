from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q4_3"
points = 5


@test_case(points=5, hidden=True)
def test_q4_3_value(histogram_column_y):
    """
    Test if `histogram_column_y` is correctly assigned to 2.
    """
    expected_value = 2
    assert histogram_column_y == expected_value, \
        f"Expected {expected_value}, but got {histogram_column_y}"