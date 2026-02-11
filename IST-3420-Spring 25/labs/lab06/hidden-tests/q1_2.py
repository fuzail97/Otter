from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_2"
points = 3

@test_case(points=3, hidden=True)
def test_q1_2_exact_value(expected_proportion_correct):
    """
    Check if the proportion is exactly 0.5.
    """
    assert expected_proportion_correct == 0.5, (
        f"Expected the proportion to be exactly 0.5, but got {expected_proportion_correct}."
    )
