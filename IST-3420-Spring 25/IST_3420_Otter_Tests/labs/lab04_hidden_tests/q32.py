from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q32"
points = 4

@test_case(points=1, hidden=True)
def test_q32_num_columns(compensation):
    """
    Test if the compensation table has exactly 10 columns.
    """
    assert compensation.num_columns == 10, f"Expected 10 columns, but got {compensation.num_columns}"

@test_case(points=1, hidden=True)
def test_q32_column_exists(compensation):
    """
    Test if 'Total Pay ($)' exists in the table.
    """
    assert "Total Pay ($)" in compensation.labels, "The 'Total Pay ($)' column is missing."

@test_case(points=2, hidden=True)
def test_q32_first_value_check(compensation):
    """
    Test if the first value in 'Total Pay ($)' is correct.
    """
    expected_value = 53250000.0  
    actual_value = compensation.column("Total Pay ($)").item(0)  
    
    assert np.isclose(actual_value, expected_value, atol=1e-2), \
        f"Expected first value {expected_value}, but got {actual_value}."

