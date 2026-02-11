# q03_4.py  ── tests for the element-wise division step
from otter.test_files import test_case
import numpy as np
from datascience import *
import math          

OK_FORMAT = False
name   = "q03_4"
points = 5          

# Expected result of arr1 / arr2  when
# arr1 = [0 1 2 3 4]   and   arr2 = [5 6 7 8 9]
EXPECTED = np.array([0.0, 0.1666667, 0.28571429, 0.375, 0.44444444])

@test_case(points=5, hidden=True)
def test_q03_4_divided(divided):
    """
    `divided` must equal element-wise division of arr1 by arr2:
    [0.0, 0.1666667, 0.28571429, 0.375, 0.44444444]
    """
    # type and shape
    assert isinstance(divided, np.ndarray), \
        f"Expected numpy.ndarray, got {type(divided)}."
    assert divided.shape == (5,), \
        f"Expected shape (5,), got {divided.shape}."

    # numerical match (tolerates tiny FP error)
    assert np.allclose(divided, EXPECTED, atol=1e-6), \
        f"Expected {EXPECTED.tolist()}, got {divided.tolist()}"
