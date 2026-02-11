from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_7"
points = 4

@test_case(points=4, hidden=True)
def test_q1_7_value(burritos_less_than_six):
    """
    Check if burritos_less_than_six is within a reasonable range.
    """
    expected_value = 23  
    tolerance = 3
    assert abs(burritos_less_than_six - expected_value) <= tolerance, \
        f"Expected approximately {expected_value} (±{tolerance}), but got {burritos_less_than_six}."
