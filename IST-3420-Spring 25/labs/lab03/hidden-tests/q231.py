from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q231"
points = 4

@test_case(points=1, hidden=True)
def test_q231_type_check(population_rounded):
    """
    Test if `population_rounded` is of type numpy.ndarray.
    """
    assert isinstance(population_rounded, np.ndarray), \
        f"Expected type numpy.ndarray but got {type(population_rounded)}"

@test_case(points=3, hidden=True)
def test_q231_rounding(population_rounded, population_amounts):
    """
    Test if `population_rounded` correctly rounds `population_amounts` to the nearest million.
    """
    expected_rounded = np.round(population_amounts, -6)

    assert np.array_equal(population_rounded, expected_rounded), \
        f"Expected rounded array {expected_rounded}, but got {population_rounded}"
    
    expected_sum = np.sum(expected_rounded)
    actual_sum = np.sum(population_rounded)

    assert actual_sum == expected_sum, \
        f"Expected total population sum {expected_sum}, but got {actual_sum}"