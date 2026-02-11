from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q2_3"
points = 4

@test_case(points=4, hidden=True)
def test_west_births(west_births):
    """
    Test if the value of `west_births` is correctly computed as the total number of births in region 4 (Western US).
    """
    expected_value = 979657  
    assert west_births == expected_value, \
        f"Expected west_births to be {expected_value}, but got {west_births}"