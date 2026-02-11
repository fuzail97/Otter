from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q3_3"
points = 4

@test_case(points=4, hidden=True)
def test_q3_3_value(unit_meaning):
    """
    Test if the `unit_meaning` is correct.
    """
    expected_value = 1
    assert unit_meaning == expected_value, \
        f"Expected unit_meaning to be {expected_value}, but got {unit_meaning}"
