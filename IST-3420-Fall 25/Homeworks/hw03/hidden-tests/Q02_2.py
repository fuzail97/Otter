from otter.test_files import test_case
import numpy as np
from datascience import *
import math                 

OK_FORMAT = False
name   = "q02_2"
points = 5             
@test_case(points=2.5, hidden=True)
def test_q02_2_array(arr_2d):
    """
    arr_2d must be exactly:
    [[1, 2, 3],
     [5, 5, 5],
     [7, 8, 9]]
    """
    expected = np.array([[1, 2, 3],
                         [5, 5, 5],
                         [7, 8, 9]])
    assert np.array_equal(arr_2d, expected), \
        f"Expected array {expected.tolist()}, but got {arr_2d.tolist()}."


@test_case(points=2.5, hidden=True)
def test_q02_2_shape(arr_2d):
    """
    arr_2d.shape must equal (3, 3)
    """
    expected_shape = (3, 3)
    assert arr_2d.shape == expected_shape, \
        f"Expected shape {expected_shape}, but got {arr_2d.shape}."
