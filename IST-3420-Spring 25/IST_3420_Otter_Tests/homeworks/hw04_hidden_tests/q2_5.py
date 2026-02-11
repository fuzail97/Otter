
from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q2_5"
points = 4

@test_case(points=4, hidden=True)
def test_q2_5_value(num_over_125k):
    """
    Check if num_over_125k is correctly computed.
    """
    expected_value = 23  
    assert num_over_125k == expected_value, \
        f"Expected {expected_value}, but got {num_over_125k}"