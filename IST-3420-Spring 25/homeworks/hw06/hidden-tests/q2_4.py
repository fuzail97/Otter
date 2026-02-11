from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q2_4"
points = 3

@test_case(points=3, hidden=True)
def test_q2_4(lone_winners):
    """
    Check that the value of lone_winners is close to the expected value.
    """
    expected_value = (18 / 38) ** 10 + (18 / 38) ** 10 + (2 / 38) ** 10
    assert np.isclose(lone_winners, expected_value, atol=1e-8), (
        f"Expected {expected_value}, but got {lone_winners}."
    )