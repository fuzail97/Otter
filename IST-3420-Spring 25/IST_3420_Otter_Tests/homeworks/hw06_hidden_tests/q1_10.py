from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_10"
points = 2

@test_case(points=1, hidden=True)
def test_q1_10_array_type(histogram_statements):
    """
    Check that histogram_statements is a numpy array.
    """
    assert isinstance(histogram_statements, np.ndarray), "Expected histogram_statements to be a numpy array."

@test_case(points=1, hidden=True)
def test_q1_10_elements_range(histogram_statements):
    """
    Check that all elements in histogram_statements are between 1 and 3 (inclusive).
    """
    assert all(1 <= element <= 3 for element in histogram_statements), (
        f"Expected all elements to be between 1 and 3, but got {histogram_statements}."
    )
