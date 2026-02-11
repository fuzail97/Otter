from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_9"
points = 4

@test_case(points=1.5, hidden=True)
def test_q1_9_proportion_range(proportion_greater_or_equal):
    """
    Check that the proportion_greater_or_equal is a number between 0 and 1.
    """
    assert isinstance(proportion_greater_or_equal, (int, float)), "Expected proportion_greater_or_equal to be a number."
    assert 0 <= proportion_greater_or_equal <= 1, (
        f"Expected proportion_greater_or_equal between 0 and 1, but got {proportion_greater_or_equal}."
    )

@test_case(points=2.5, hidden=True)
def test_q1_9_proportion_calculation(proportion_greater_or_equal, simulated_statistics, observed_statistic):
    """
    Check that the proportion calculation is correct using np.count_nonzero.
    """
    expected_count = np.count_nonzero(simulated_statistics >= observed_statistic)
    calculated_count = int(proportion_greater_or_equal * len(simulated_statistics))
    assert calculated_count == expected_count, (
        f"Expected count {expected_count}, but got {calculated_count}."
    )
