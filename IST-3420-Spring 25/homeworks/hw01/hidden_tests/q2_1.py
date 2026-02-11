from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q2_1"
points = 4 

@test_case(points=4, hidden=True)
def test_q2_1_correctness(characters_q1):
    """
    Check if characters_q1 is correctly set to 2.
    """
    expected_value = 2
    assert characters_q1 == expected_value, \
        f"Expected `characters_q1` to be {expected_value}, but got {characters_q1}"