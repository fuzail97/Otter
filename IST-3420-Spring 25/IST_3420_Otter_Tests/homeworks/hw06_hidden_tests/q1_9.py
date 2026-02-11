from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_9"
points = 5

@test_case(points=3, hidden=True)
def test_q1_9_type(simulated_gains_split):
    """
    Check that simulated_gains_split is a numpy ndarray.
    """
    assert isinstance(simulated_gains_split, np.ndarray), (
        f"Expected type np.ndarray, but got {type(simulated_gains_split)}."
    )

@test_case(points=2, hidden=True)
def test_q1_9_elements(simulated_gains_split):
    """
    Check that all elements in simulated_gains_split are either float or numpy float types.
    """
    for i, val in enumerate(simulated_gains_split):
        assert isinstance(val, (float, np.float64)), (
            f"Element at index {i} is not a float. Got type {type(val)}."
        )
