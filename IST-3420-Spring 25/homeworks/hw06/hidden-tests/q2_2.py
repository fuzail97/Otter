from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q2_2"
points = 3

@test_case(points=3, hidden=True)
def test_q2_2(no_green):
    """
    Check that the value of no_green is close to the expected value.
    """
    expected_value = (36 / 38) ** 10
    assert np.isclose(no_green, expected_value, atol=1e-8), (
        f"Expected {expected_value}, but got {no_green}."
    )