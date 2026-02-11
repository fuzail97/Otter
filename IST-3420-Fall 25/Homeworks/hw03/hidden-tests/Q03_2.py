from otter.test_files import test_case
import numpy as np
from datascience import *
import math          

OK_FORMAT = False
name   = "q03_2"
points = 5         

EXPECTED = np.array([-5, -5, -5, -5, -5])

@test_case(points=5, hidden=True)
def test_q03_2_difference(difference):
    """
    `difference` must equal [-5, -5, -5, -5, -5].
    """
    assert isinstance(difference, np.ndarray), \
        f"Expected numpy.ndarray, got {type(difference)}."

    assert np.array_equal(difference, EXPECTED), \
        f"Expected array {EXPECTED.tolist()}, got {difference.tolist()}."
