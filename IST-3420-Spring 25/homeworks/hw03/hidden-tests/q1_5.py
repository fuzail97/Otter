from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_5"
points = 4

@test_case(points=2, hidden=True)
def test_q1_5_table_sorted(by_pter):
    """
    Test if `by_pter` table is sorted by 'PTER' in descending order.
    """
    pter_values = by_pter.column('PTER')
    assert all(pter_values[i] >= pter_values[i + 1] for i in range(len(pter_values) - 1)), \
        "The `by_pter` table is not sorted in descending order by the 'PTER' column."

@test_case(points=2, hidden=True)
def test_q1_5_first_row(by_pter):
    """
    Test if the first row of `by_pter` matches the expected top row.
    """
    expected_row = ['2009-07-01', 10.8089, 12.7404, 1.9315]
    actual_row = by_pter.select('Date', 'NEI', 'NEI-PTER', 'PTER').row(0)