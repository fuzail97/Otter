from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q523"
points = 2

@test_case(points=2, hidden=True)
def test_sum_of_bills(sum_of_bills):
    """
    Test if the sum of all bills is correct.
    """
    expected_sum = 1795730.06
    assert round(sum_of_bills, 2) == expected_sum, \
        f"Expected {expected_sum} but got {round(sum_of_bills, 2)}"


