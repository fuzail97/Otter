from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q4_2"
points = 3

@test_case(points=3, hidden=True)
def test_q4_2_statistic_choice(statistic_choice):
    """
    Check that the statistic choice is either 1 or 3.
    """
    expected_choices = [1, 3]
    assert statistic_choice in expected_choices, (
        f"Expected statistic_choice to be one of {expected_choices}, but got {statistic_choice}."
    )