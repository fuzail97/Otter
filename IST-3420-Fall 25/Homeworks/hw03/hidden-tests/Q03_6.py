# q03_6.py  ── tests for the maximum‐value step
from otter.test_files import test_case
import numpy as np
from datascience import *
import math          

OK_FORMAT = False
name   = "q03_6"
points = 5         

@test_case(points=5, hidden=True)
def test_q03_6_max_value(max_value):
    """
    `max_value` must be 4.

    Accept:
    • a regular Python int   → 4  
    • any NumPy integer scalar whose value is 4
      (e.g., np.int32(4), np.int64(4), etc.)
    """
    expected = 4

    # If it's a NumPy scalar, convert to the underlying Python value
    if isinstance(max_value, np.generic):
        max_value = max_value.item()

    assert isinstance(max_value, int), \
        f"Expected an int, got {type(max_value)}."

    assert max_value == expected, \
        f"Expected {expected}, got {max_value}."
