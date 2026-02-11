from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q5_1_1"
points = 3

@test_case(points=3, hidden=True)
def test_q5_1_1_min_length_difference(min_length_difference):
    assert min_length_difference != ..., "min_length_difference is not assigned a value."
    assert round(min_length_difference, 5) == 3.9, \
        f"Expected 3.9, but got {round(min_length_difference, 5)}."