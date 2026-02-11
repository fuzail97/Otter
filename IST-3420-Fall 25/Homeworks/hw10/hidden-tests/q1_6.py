from otter.test_files import test_case
import pandas as pd
import numpy as np

OK_FORMAT = False

name = "q1_6"
points = 10

@test_case(points=4, hidden=False)
def test_k_type(k):
    """
    Test if `k` is an integer.
    """
    assert isinstance(k, (int, np.integer)), f"Expected k to be an integer, but got {type(k)}"
    assert k > 0, "k must be a positive number"

@test_case(points=6, hidden=True)
def test_k_value_static(k):
    """
    Test if `k` is the correct static value (47).
    """
    assert k == 47, f"Expected k to be 47, but got {k}"