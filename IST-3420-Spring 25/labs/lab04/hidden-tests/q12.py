from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q12"
points = 4

@test_case(points=4, hidden=True)
def test_q1_2_value(a_percentage):
    """
    Check if a_percentage is correctly computed from a_proportion.
    """
    expected_value = 70.71067811865476
    assert np.isclose(a_percentage, expected_value, atol=1e-5), \
        f"Expected {expected_value} (±1e-5), but got {a_percentage}"