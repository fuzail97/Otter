from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q511"
points = 4

@test_case(points=1, hidden=True)
def test_collection_times_type(collection_times):
    """
    Test if `collection_times` is a numpy array.
    """
    assert isinstance(collection_times, np.ndarray), \
        f"Expected type np.ndarray but got {type(collection_times)}"

@test_case(points=1, hidden=True)
def test_collection_times_length(collection_times):
    """
    Test if `collection_times` has 744 elements (31 days * 24 hours).
    """
    expected_length = 31 * 24
    assert len(collection_times) == expected_length, \
        f"Expected length {expected_length} but got {len(collection_times)}"

@test_case(points=1, hidden=True)
def test_collection_times_element_12(collection_times):
    """
    Test if the 13th element (index 12) is 43200 seconds (12 hours).
    """
    expected_value = 12 * 3600  
    actual_value = collection_times.item(12)
    assert actual_value == expected_value, \
        f"Expected value {expected_value} at index 12, but got {actual_value}"

@test_case(points=1, hidden=True)
def test_collection_times_max_value(collection_times):
    """
    Test if the maximum value in `collection_times` is 2674800 seconds.
    """
    expected_max_value = ((31 * 24)-1) * 3600 
    actual_max_value = np.max(collection_times)
    assert actual_max_value == expected_max_value, \
        f"Expected max value {expected_max_value} but got {actual_max_value}"