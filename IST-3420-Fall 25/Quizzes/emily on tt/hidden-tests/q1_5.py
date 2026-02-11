from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_5"
points = 3



@test_case(points=1.5, hidden=True)
def test_q1_5_thirty(statistic):
    """
    Check that the statistic function returns approximately 30 for the given inputs.
    """
    result = statistic(0.6, 0.3)
    assert np.isclose(result, 30, atol=1e-8), f"Expected 30, got {result}."

@test_case(points=1.5, hidden=True)
def test_q1_5_ten(statistic):
    """
    Check that the statistic function returns approximately 10 for the given inputs.
    """
    result = statistic(0.9, 0.8)
    assert np.isclose(result, 10, atol=1e-8), f"Expected 10, got {result}."

