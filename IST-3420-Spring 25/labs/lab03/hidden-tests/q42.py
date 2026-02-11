from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q42"
points = 4

@test_case(points=2, hidden=True)
def test_before_2000_avg(before_2000_avg):
    """
    Test if the average rating for movies released before 2000 is correct.
    """
    expected_avg = 8.2783625731
    assert np.isclose(before_2000_avg, expected_avg, atol=0.01), \
        f"Expected average rating before 2000 to be approximately {expected_avg}, but got {before_2000_avg}"

@test_case(points=2, hidden=True)
def test_after_or_in_2000_avg(after_or_in_2000_avg):
    """
    Test if the average rating for movies released in or after 2000 is correct.
    """
    expected_avg = 8.23797468354
    assert np.isclose(after_or_in_2000_avg, expected_avg, atol=0.01), \
        f"Expected average rating for movies released in or after 2000 to be approximately {expected_avg}, but got {after_or_in_2000_avg}"