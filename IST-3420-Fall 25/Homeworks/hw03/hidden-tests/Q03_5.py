# q03_5.py  ── tests for the minimum‐value step
from otter.test_files import test_case
import numpy as np
from datascience import *
import math          

OK_FORMAT = False
name   = "q03_5"
points = 5          

@test_case(points=5, hidden=True)
def test_q03_5_min_value(min_value):
    """
    `min_value` must be the integer 0.  
    Accept either a built-in Python int/float *or* any NumPy
    scalar type whose value equals 0 (e.g., np.int64(0)).
    """
    # Convert to plain Python scalar for a single equality test
    if isinstance(min_value, np.generic):
        numeric_value = min_value.item()
    else:
        numeric_value = min_value

    assert isinstance(numeric_value, (int, float)), \
        f"Expected a numeric type, got {type(min_value)}."

    assert numeric_value == 0, \
        f"Expected 0, got {numeric_value}."
