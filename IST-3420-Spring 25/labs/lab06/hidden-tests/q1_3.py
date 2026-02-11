from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_3"
points = 3

@test_case(points=3, hidden=True)
def test_q1_3_correct_value(valid_stat):
    """
    Check that valid_stat contains the number 2 if it is an array, or is equal to 2 if it is a number.
    """
    if isinstance(valid_stat, np.ndarray):
        assert len(valid_stat) == 1 and valid_stat[0] == 2, (
            f"Expected valid_stat to be an array containing only the number 2, but got {valid_stat}."
        )
    else:
        assert valid_stat == 2, (
            f"Expected valid_stat to be the number 2, but got {valid_stat}."
        )
