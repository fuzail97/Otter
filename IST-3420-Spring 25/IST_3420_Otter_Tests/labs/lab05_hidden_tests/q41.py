from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q41"
points = 4

@test_case(points=4, hidden=True)
def test_q41_lower_bound(total_score):
    """
    Test if total_score is greater than 2800.
    """
    assert total_score > 2800, f"Expected total_score to be greater than 2800, but got {total_score}"
