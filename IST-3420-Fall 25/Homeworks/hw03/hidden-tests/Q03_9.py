# q03_9.py  ── tests for the square-root step
from otter.test_files import test_case
import numpy as np
from datascience import *
import math          

OK_FORMAT = False
name   = "q03_9"
points = 5       

@test_case(points=5, hidden=True)
def test_q03_9_square_root(square_root):
    """
    With arr1 = [0, 1, 2, 3, 4], `np.sqrt(arr1)` must give

        [0.0, 1.0, √2, √3, 2.0]

    The test:
    • verifies type and shape  
    • uses `np.allclose` (±1e-7) to allow normal FP round-off
    """
    expected = np.array([0.0, 1.0, np.sqrt(2), np.sqrt(3), 2.0])

    # basic structure
    assert isinstance(square_root, np.ndarray), \
        f"Expected numpy.ndarray, got {type(square_root)}."
    assert square_root.shape == (5,), \
        f"Expected shape (5,), got {square_root.shape}."

    # numerical match
    assert np.allclose(square_root, expected, atol=1e-7), \
        f"Expected {expected.tolist()}, got {square_root.tolist()}."
