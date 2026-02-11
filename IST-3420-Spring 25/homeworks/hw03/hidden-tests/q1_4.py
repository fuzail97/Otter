from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_4"
points = 4

@test_case(points=2, hidden=True)
def test_q1_4_first_element(pter):
    """
    Test if the first element of the `pter` array is correct.
    """
    expected_value = 1.0746
    assert abs(pter.item(0) - expected_value) < 1e-4, \
        f"Expected first element to be approximately {expected_value}, but got {pter.item(0)}"

@test_case(points=2, hidden=True)
def test_q1_4_specific_element(pter):
    """
    Test if a specific element of the `pter` array is correct.
    """
    expected_value = 1.1282
    assert abs(pter.item(6) - expected_value) < 1e-4, \
        f"Expected element at position 6 to be approximately {expected_value}, but got {pter.item(6)}"