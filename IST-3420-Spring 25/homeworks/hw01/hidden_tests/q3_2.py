from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q3_2"
points = 4  

@test_case(points=4, hidden=True)
def test_names_q2_value(names_q2):
    """
    Test that the correct answer (4) is selected for `names_q2`.
    """
    expected_answer = 4
    assert names_q2 == expected_answer, f"Expected `names_q2` to be {expected_answer}, but got {names_q2}"
