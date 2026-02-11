from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q2_6"
points = 2

@test_case(points=2, hidden=True)
def test_q2_6(lottery_option):
    """
    Check that the value of lottery_option is 2.
    """
    assert lottery_option == 2, f"Expected 2, but got {lottery_option}."