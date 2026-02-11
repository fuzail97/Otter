# q03_8.py  ── tests for arr1.argmax() result
from otter.test_files import test_case
import numpy as np
from datascience import *
import math          

OK_FORMAT = False
name   = "q03_8"
points = 5          

@test_case(points=5, hidden=True)
def test_q03_8_argmax(index):
    """
    arr1 = [0,1,2,3,4] ➜ argmax should return 4.

    Accept both:
    • a regular Python int 4
    • any NumPy integer scalar whose value is 4
    """
    expected = 4

    # Convert NumPy scalar → native Python int
    if isinstance(index, np.generic):
        index = index.item()

    assert isinstance(index, int), \
        f"Expected int, got {type(index)}."

    assert index == expected, \
        f"Expected {expected}, got {index}."
