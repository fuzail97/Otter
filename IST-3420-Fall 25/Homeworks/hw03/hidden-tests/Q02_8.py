from otter.test_files import test_case
import numpy as np
from datascience import *
import math          

OK_FORMAT = False
name   = "q02_8"
points = 5        

# Ground-truth slice when arr_int (seed 100) is reshaped 6×4
EXPECTED = np.array([
    [53, 99, 54, 67],   # row 2  (0-indexed)
    [99, 15, 35, 25],   # row 3
])

# -------------------------------------------------
# 1) First middle row
# -------------------------------------------------
@test_case(points=2.5, hidden=True)
def test_q02_8_first_row(mid_rows):
    """
    mid_rows[0] must equal [53, 99, 54, 67]
    """
    expected = EXPECTED[0]
    assert np.array_equal(mid_rows[0], expected), \
        f"Expected first row {expected.tolist()}, got {mid_rows[0].tolist()}."

# -------------------------------------------------
# 2) Second middle row
# -------------------------------------------------
@test_case(points=2.5, hidden=True)
def test_q02_8_second_row(mid_rows):
    """
    mid_rows[1] must equal [99, 15, 35, 25]
    """
    expected = EXPECTED[1]
    assert np.array_equal(mid_rows[1], expected), \
        f"Expected second row {expected.tolist()}, got {mid_rows[1].tolist()}."
