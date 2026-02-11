from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_3"
points = 4


@test_case(points=2, hidden=True)
def test_greatest_nei_length(greatest_nei):
    """
    Test if `greatest_nei` has 11 rows.
    """
    assert greatest_nei.num_rows == 11, \
        f"Expected 11 rows in `greatest_nei`, but got {greatest_nei.num_rows}."

@test_case(points=2, hidden=True)
def test_greatest_nei_first_row(greatest_nei):
    """
    Test if the first row of `greatest_nei` has the correct values.
    """
    expected_first_row = ['2009-10-01', 10.9698, 12.8557]
    actual_first_row = greatest_nei.select('Date', 'NEI', 'NEI-PTER').row(0)

    assert actual_first_row[0] == expected_first_row[0], \
        f"Expected date '{expected_first_row[0]}', but got '{actual_first_row[0]}'"
    assert abs(actual_first_row[1] - expected_first_row[1]) < 1e-4, \
        f"Expected NEI value {expected_first_row[1]}, but got {actual_first_row[1]}"
    assert abs(actual_first_row[2] - expected_first_row[2]) < 1e-4, \
        f"Expected NEI-PTER value {expected_first_row[2]}, but got {actual_first_row[2]}"
