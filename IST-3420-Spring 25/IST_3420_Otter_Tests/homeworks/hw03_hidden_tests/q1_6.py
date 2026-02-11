from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_6"
points = 4


@test_case(points=1, hidden=True)
def test_q1_6_table_structure(pter_over_time):
    """
    Test if `pter_over_time` table has the correct structure and columns.
    """
    expected_columns = ["Date", "NEI", "NEI-PTER", "Year", "PTER"]
    assert list(pter_over_time.labels) == expected_columns, \
        f"Expected columns {expected_columns} but got {list(pter_over_time.labels)}"

@test_case(points=3, hidden=True)
def test_q1_6_first_row(pter_over_time):
    """
    Test if the first row of the table is correct.
    """
    expected_first_row = ['1994-01-01', 10.0974, 11.172, 1994, 1.0746]
    actual_first_row = pter_over_time.row(0)
    
    assert actual_first_row[0] == expected_first_row[0], \
        f"Expected date '{expected_first_row[0]}', but got '{actual_first_row[0]}'"
    assert abs(actual_first_row[1] - expected_first_row[1]) < 1e-4, \
        f"Expected NEI value {expected_first_row[1]}, but got {actual_first_row[1]}"
    assert abs(actual_first_row[2] - expected_first_row[2]) < 1e-4, \
        f"Expected NEI-PTER value {expected_first_row[2]}, but got {actual_first_row[2]}"
    assert actual_first_row[3] == expected_first_row[3], \
        f"Expected Year {expected_first_row[3]}, but got {actual_first_row[3]}"
    assert abs(actual_first_row[4] - expected_first_row[4]) < 1e-4, \
        f"Expected PTER value {expected_first_row[4]}, but got {actual_first_row[4]}"

