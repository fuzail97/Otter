from otter.test_files import test_case
import numpy as np
from datascience import *
import math          

OK_FORMAT = False
name   = "q02_9"
points = 5        

EXPECTED = np.array([
    [99, 54, 67],
    [15, 35, 25],
    [61, 59, 17],
    [94, 87,  3],
])

@test_case(points=5, hidden=True)
def test_q02_9_subset(subset):
    """
    subset must exactly equal the 4×3 slice shown in the prompt.
    """
    assert isinstance(subset, np.ndarray), \
        f"Expected numpy.ndarray, got {type(subset)}."
    assert np.array_equal(subset, EXPECTED), \
        f"Expected subset {EXPECTED.tolist()}, but got {subset.tolist()}."
