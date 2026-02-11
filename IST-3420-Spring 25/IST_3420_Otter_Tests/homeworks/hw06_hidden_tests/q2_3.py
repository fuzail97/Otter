from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q2_3"
points = 3

@test_case(points=3, hidden=True)
def test_q2_3(at_least_one_green):
    """
    Check that the value of at_least_one_green is close to the expected value.
    """
    expected_value = 1 - (36 / 38) ** 10
    assert np.isclose(at_least_one_green, expected_value, atol=1e-8), (
        f"Expected {expected_value}, but got {at_least_one_green}."
    )