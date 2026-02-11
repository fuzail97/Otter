from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q2_1"
points = 3

@test_case(points=3, hidden=True)
def test_q2_1(first_three_black):
    """
    Check that the value of first_three_black is close to the expected value.
    """
    expected_value = (18 / 38) ** 3
    assert np.isclose(first_three_black, expected_value, atol=1e-8), (
        f"Expected {expected_value}, but got {first_three_black}."
    )
