from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q2_5"
points = 2

@test_case(points=2, hidden=True)
def test_q2_5(toys_option):
    """
    Check that the value of toys_option is 1.
    """
    assert toys_option == 1, f"Expected 1, but got {toys_option}."