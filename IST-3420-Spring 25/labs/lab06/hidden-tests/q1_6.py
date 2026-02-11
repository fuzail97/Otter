from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_6"
points = 3

@test_case(points=3, hidden=True)
def test_q1_6_observed_statistic(statistic):
    """
    Check that the statistic function returns approximately 6.0 for the given inputs.
    """
    result = statistic(0.5, 0.44)
    assert np.isclose(result, 6.0, atol=1e-8), f"Expected 6.0, got {result}."
