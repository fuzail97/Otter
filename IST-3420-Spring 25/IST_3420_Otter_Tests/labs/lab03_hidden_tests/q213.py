from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q213"
points = 4


@test_case(points=2, hidden=True)
def test_q213_type_and_length(multiples_of_99):
    """
    Test if multiples_of_99 is a numpy array and has the correct length.
    """
    # Check if the output is a numpy array
    assert isinstance(multiples_of_99, np.ndarray), "The output should be a numpy array."
    
    # Check if the length of the array is correct
    expected_length = len(np.arange(0, 10000, 99))
    assert len(multiples_of_99) == expected_length, \
        f"Expected length {expected_length}, but got {len(multiples_of_99)}."

@test_case(points=2, hidden=True)
def test_q213_values(multiples_of_99):
    """
    Test if multiples_of_99 contains the correct multiples of 99 up to 9999.
    """
    expected_array = np.arange(0, 10000, 99)
    assert all(multiples_of_99 == expected_array), \
        f"Expected array {expected_array}, but got {multiples_of_99}."
