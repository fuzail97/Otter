from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False


name = "q3_3_1"
points = 3  

@test_case(points=1, hidden=True)
def test_q3_3_1_time(time):
    assert time != ..., "You must replace '...' with the correct value."
    assert isinstance(time, (int, float)), "Expected 'time' to be a number (int or float)."
    assert round(time, 5) == 1.2, f"Expected 1.2, but got {time}."

@test_case(points=2, hidden=True)
def test_q3_3_1_distance(estimated_distance_m):
    assert estimated_distance_m != ..., "You must replace '...' with the correct value."
    assert isinstance(estimated_distance_m, (int, float)), "Expected 'estimated_distance_m' to be a number (int or float)."
    assert round(estimated_distance_m, 5) == 1.13, f"Expected 1.13, but got {estimated_distance_m}."
