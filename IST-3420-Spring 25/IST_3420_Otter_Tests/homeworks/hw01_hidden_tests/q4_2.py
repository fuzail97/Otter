from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q4_2"
points = 4 

@test_case(points=4, hidden=True)
def test_smallest_change_major_value(smallest_change_major):
    """
    Test that `smallest_change_major` corresponds to the major with the smallest absolute difference.
    """
    gender_diff = abs(28 - 17)
    linguistics_diff = abs(67 - 49)
    rhetoric_diff = abs(56 - 113)

    differences = [gender_diff, linguistics_diff, rhetoric_diff]
    expected_value = differences.index(min(differences)) + 1  # +1 since the question uses 1-based indexing
    assert smallest_change_major == expected_value, f"Expected `smallest_change_major` to be {expected_value}, but got {smallest_change_major}"
