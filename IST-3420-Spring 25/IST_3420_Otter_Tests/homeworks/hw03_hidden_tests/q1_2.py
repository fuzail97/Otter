from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_2"
points = 4


@test_case(points=2, hidden=True)
def test_q1_2_by_nei_sorting(by_nei):
    """
    Test if `by_nei` is sorted by 'NEI' in descending order.
    """
    nei_values = by_nei.column('NEI')
    assert all(nei_values[i] >= nei_values[i+1] for i in range(len(nei_values) - 1)), \
        "The `by_nei` table is not sorted in descending order by the 'NEI' column."
    
    expected_first_row = ['2009-10-01', 10.9698, 12.8557]
    actual_first_row = by_nei.select('Date', 'NEI', 'NEI-PTER').row(0)
    
    assert actual_first_row[0] == expected_first_row[0], \
        f"Expected date '{expected_first_row[0]}', but got '{actual_first_row[0]}'"
    assert abs(actual_first_row[1] - expected_first_row[1]) < 1e-4, \
        f"Expected NEI value {expected_first_row[1]}, but got {actual_first_row[1]}"
    assert abs(actual_first_row[2] - expected_first_row[2]) < 1e-4, \
        f"Expected NEI-PTER value {expected_first_row[2]}, but got {actual_first_row[2]}"

@test_case(points=2, hidden=True)
def test_q1_2_by_nei_pter_sorting(by_nei_pter):
    """
    Test if `by_nei_pter` is sorted by 'NEI-PTER' in descending order.
    """
    nei_pter_values = by_nei_pter.column('NEI-PTER')
    assert all(nei_pter_values[i] >= nei_pter_values[i+1] for i in range(len(nei_pter_values) - 1)), \
        "The `by_nei_pter` table is not sorted in descending order by the 'NEI-PTER' column."
    
    expected_second_row = ['2009-07-01', 10.8089, 12.7404]
    actual_second_row = by_nei_pter.select('Date', 'NEI', 'NEI-PTER').row(1)

    assert actual_second_row[0] == expected_second_row[0], \
        f"Expected date '{expected_second_row[0]}', but got '{actual_second_row[0]}'"
    assert abs(actual_second_row[1] - expected_second_row[1]) < 1e-4, \
        f"Expected NEI value {expected_second_row[1]}, but got {actual_second_row[1]}"
    assert abs(actual_second_row[2] - expected_second_row[2]) < 1e-4, \
        f"Expected NEI-PTER value {expected_second_row[2]}, but got {actual_second_row[2]}"
