from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_8"
points = 4

@test_case(points=1, hidden=True)
def test_q1_8_length(simulated_statistics):
    """
    Check that the length of the simulated statistics is 1000.
    """
    assert len(simulated_statistics) == 1000, f"Expected length 1000, got {len(simulated_statistics)}."

@test_case(points=1, hidden=True)
def test_q1_8_range_upper(simulated_statistics):
    """
    Check that all elements in the simulated statistics are less than or equal to 30.
    """
    assert np.all(simulated_statistics <= 30), f"Expected all values to be <= 30, but got {simulated_statistics}."

@test_case(points=1, hidden=True)
def test_q1_8_range_lower(simulated_statistics):
    """
    Check that all elements in the simulated statistics are greater than or equal to 0.
    """
    assert np.all(simulated_statistics >= 0), f"Expected all values to be >= 0, but got {simulated_statistics}."

@test_case(points=1, hidden=True)
def test_q1_8_statistic_value(simulation_and_statistic, model_proportions, expected_proportion_correct):
    """
    Check that the statistic value is within a reasonable range [0, 25].
    """
    one_simulated_stat = simulation_and_statistic(model_proportions, expected_proportion_correct)
    assert 0 <= one_simulated_stat <= 25, f"Expected statistic between 0 and 25, but got {one_simulated_stat}."
