from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q2_2"
points = 4 

@test_case(points=4, hidden=True)
def test_q2_2_value(characters_q2):
    """
    Test that the correct answer for `characters_q2` is 1.
    """
    expected_value = 1
    assert characters_q2 == expected_value, f"Expected {expected_value}, but got {characters_q2}"
