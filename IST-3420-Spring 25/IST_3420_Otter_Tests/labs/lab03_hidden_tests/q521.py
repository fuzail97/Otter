from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q521"
points = 4

@test_case(points=1, hidden=True)
def test_total_charges_type(total_charges):
    """
    Test if `total_charges` is a numpy array.
    """
    assert isinstance(total_charges, np.ndarray), \
        f"Expected type numpy.ndarray but got {type(total_charges)}"

@test_case(points=3, hidden=True)
def test_total_charges_values(total_charges):
    """
    Test if `total_charges` contains the correct total charges after adding the tip.
    """
    expected_values = np.array([24.144, 47.88, 37.212])
    assert np.allclose(total_charges, expected_values, atol=1e-6), \
        f"Expected {expected_values} but got {total_charges}"
