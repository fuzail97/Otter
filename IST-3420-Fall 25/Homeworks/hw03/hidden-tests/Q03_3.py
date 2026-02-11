from otter.test_files import test_case
import numpy as np
from datascience import *
import math          

OK_FORMAT = False
name   = "q03_3"
points = 5           

# Expected product: [0*5, 1*6, 2*7, 3*8, 4*9]
EXPECTED = np.array([0, 6, 14, 24, 36])

@test_case(points=5, hidden=True)
def test_q03_3_multiplied(multiplied):
    """
    `multiplied` must equal [0, 6, 14, 24, 36].
    """
    assert isinstance(multiplied, np.ndarray), \
        f"Expected numpy.ndarray, got {type(multiplied)}."

    assert np.array_equal(multiplied, EXPECTED), \
        f"Expected array {EXPECTED.tolist()}, got {multiplied.tolist()}."
