from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q2_1"
points = 4

@test_case(points=4, hidden=True)
def test_q2_1_value(us_birth_rate):
    """
    Test if the `us_birth_rate` is correct.
    """
    expected_value = 0.012358536498646102
    assert abs(us_birth_rate - expected_value) < 1e-2, \
        f"Expected birth rate close to {expected_value}, but got {us_birth_rate}"

