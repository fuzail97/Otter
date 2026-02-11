from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False


name = "q3_3_2"
points = 3

@test_case(points=1, hidden=True)
def test_q3_3_2_predicted_distance(predicted_distance_m):
    assert predicted_distance_m != ..., "predicted_distance_m is not assigned."
    
    expected_value = 1.17022
    assert round(predicted_distance_m, 5) == expected_value, \
        f"Expected {expected_value}, but got {round(predicted_distance_m, 5)}."

@test_case(points=2, hidden=True)
def test_q3_3_2_difference_value(difference):
    expected_value = 0.04022
    assert round(difference, 5) == expected_value, \
        f"Expected {expected_value}, but got {round(difference, 5)}."
