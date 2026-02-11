from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q4_1"
points = 5 

@test_case(points=5, hidden=True)
def test_biggest_change_value(biggest_change):
    """
    Test that `biggest_change` is correctly calculated as the maximum absolute difference.
    """
    gender_diff = abs(28 - 17)
    linguistics_diff = abs(67 - 49)
    rhetoric_diff = abs(56 - 113)
    
    expected_value = max(gender_diff, linguistics_diff, rhetoric_diff)
    assert biggest_change == expected_value, f"Expected `biggest_change` to be {expected_value}, but got {biggest_change}"
