from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q3_4"
points = 4

@test_case(points=4, hidden=True)
def test_q3_4_values(boston_under_15, manila_under_15):
    """
    Test if `boston_under_15` and `manila_under_15` have correct values.
    """
    expected_boston_under_15 = 46.5
    expected_manila_under_15 = 21.0

    assert abs(boston_under_15 - expected_boston_under_15) < 1e-2, \
        f"Expected Boston value close to {expected_boston_under_15}, but got {boston_under_15}"
    
    assert abs(manila_under_15 - expected_manila_under_15) < 1e-2, \
        f"Expected Manila value close to {expected_manila_under_15}, but got {manila_under_15}"