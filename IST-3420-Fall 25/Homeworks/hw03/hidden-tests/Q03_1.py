from otter.test_files import test_case
import numpy as np
from datascience import *
import math         

OK_FORMAT = False
name   = "q03_1"
points = 5        

# The correct element-wise sum of arr1 = [0 1 2 3 4] and arr2 = [5 6 7 8 9]
EXPECTED = np.array([5, 7, 9, 11, 13])

@test_case(points=5, hidden=True)
def test_q03_1_sum_arr(sum_arr):
    """
    sum_arr must equal [5, 7, 9, 11, 13].
    """
    assert isinstance(sum_arr, np.ndarray), \
        f"Expected numpy.ndarray, got {type(sum_arr)}."
    assert np.array_equal(sum_arr, EXPECTED), \
        f"Expected array {EXPECTED.tolist()}, got {sum_arr.tolist()}."
