from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q3_5"
points = 4

@test_case(points=4, hidden=True)
def test_q3_5_value(boston_median_bin):
    """
    Test if `boston_median_bin` is correctly assigned to 3.
    """
    expected_value = 3
    assert boston_median_bin == expected_value, \
        f"Expected {expected_value}, but got {boston_median_bin}"
