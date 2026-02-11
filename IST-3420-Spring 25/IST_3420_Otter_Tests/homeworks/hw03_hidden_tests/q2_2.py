from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q2_2"
points = 4

@test_case(points=4, hidden=True)
def test_movers_value(movers):
    """
    Test if the variable `movers` is set to 9, indicating the correct number of states with migration rate above 1%.
    """
    expected_value = 9
    assert movers == expected_value, \
        f"Expected movers to be {expected_value}, but got {movers}"
