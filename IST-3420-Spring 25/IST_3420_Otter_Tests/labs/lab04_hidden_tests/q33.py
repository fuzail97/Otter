from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q33"
points = 4

@test_case(points=4, hidden=True)
def test_q33_value(average_total_pay):
    """
    Test if the computed average total pay is correct within a small tolerance.
    """
    expected_value = 11558613.861386139  
    assert np.isclose(average_total_pay, expected_value, atol=0.1), \
        f"Expected {expected_value}, but got {average_total_pay}"