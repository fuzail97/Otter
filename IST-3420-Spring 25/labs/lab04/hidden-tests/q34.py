from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q34"
points = 4

@test_case(points=2, hidden=True)
def test_q34_length(cash_proportion):
    """
    Check if the cash_proportion array has the correct length.
    """
    expected_length = 101  
    assert len(cash_proportion) == expected_length, f"Expected length {expected_length}, but got {len(cash_proportion)}."


@test_case(points=2, hidden=True)
def test_q34_values(cash_proportion):
    """
    Check if at least one known value in the cash_proportion array is correct.
    """
    expected_value = 0.01784038  
    assert np.isclose(cash_proportion[0], expected_value, atol=0.001), f"Expected {expected_value}, but got {cash_proportion[0]}."