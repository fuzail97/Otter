from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_5"
points = 4

@test_case(points=4, hidden=True)
def test_q1_5_value(best_california_burrito):
    """
    Check if best_california_burrito correctly stores the name of the highest-rated California burrito.
    """
    expected_value = "California Chipotle"
    assert best_california_burrito == expected_value, \
        f"Expected '{expected_value}', but got '{best_california_burrito}'."