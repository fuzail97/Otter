from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q522"
points = 4

@test_case(points=1, hidden=True)
def test_more_total_charges_type(more_total_charges):
    """
    Test if `more_total_charges` is a numpy array.
    """
    assert isinstance(more_total_charges, np.ndarray), \
        f"Expected type numpy.ndarray but got {type(more_total_charges)}"

@test_case(points=3, hidden=True)
def test_more_total_charges_values(more_total_charges, more_restaurant_bills):
    """
    Test if `more_total_charges` contains the correct total charges for 100,000 bills with a 20% tip.
    """
    expected_values = 1.2 * more_restaurant_bills  
    assert np.allclose(more_total_charges, expected_values, atol=1e-6), \
        "Total charges are incorrect. Expected values should be close to 1.2 * more_restaurant_bills."