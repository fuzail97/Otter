from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q4_1"
points = 5

@test_case(points=5, hidden=True)
def test_q4_1_value(histogram_column_x):
    """
    Test if `histogram_column_x` is correctly assigned to 3.
    """
    expected_value = 3
    assert histogram_column_x == expected_value, \
        f"Expected {expected_value}, but got {histogram_column_x}"