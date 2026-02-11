from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q3_1"
points = 4  

@test_case(points=4, hidden=True)
def test_names_q1_value(names_q1):
    """
    Test that the correct answer (2) is selected for `names_q1`.
    """
    expected_answer = 2
    assert names_q1 == expected_answer, f"Expected `names_q1` to be {expected_answer}, but got {names_q1}"