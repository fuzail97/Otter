from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q2_4"
points = 4

@test_case(points=4, hidden=True)
def test_visualization_choice(visualization):
    """
    Test if the correct visualization type is selected (Scatter Plot).
    """
    expected_value = 3  
    assert visualization == expected_value, \
        f"Expected visualization to be {expected_value} (Scatter Plot), but got {visualization}"