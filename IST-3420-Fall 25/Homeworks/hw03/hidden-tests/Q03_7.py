# q03_7.py  ── tests for the mean‐value step
from otter.test_files import test_case
import numpy as np
from datascience import *
import math          

OK_FORMAT = False
name   = "q03_7"
points = 5     

@test_case(points=5, hidden=True)
def test_q03_7_mean(arr1_mean):
    """
    The average of arr1 = [0,1,2,3,4] is 2.0.

    Accept:
    • built-in Python float  → 2.0  
    • any NumPy floating scalar whose value is 2.0
      (e.g., np.float32(2.0), np.float64(2.0))
    """
    expected = 2.0

    # Convert NumPy scalar → native Python number
    if isinstance(arr1_mean, np.generic):
        arr1_mean = arr1_mean.item()

    # Must be numeric
    assert isinstance(arr1_mean, (float, int)), \
        f"Expected numeric type, got {type(arr1_mean)}."

    # Exact comparison is fine (all representations here equal 2.0)
    assert abs(arr1_mean - expected) < 1e-12, \
        f"Expected mean {expected}, got {arr1_mean}."
