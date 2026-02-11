from otter.test_files import test_case
import numpy as np

OK_FORMAT = False

name = "q1_5"
points = 4

@test_case(points=2, hidden=True)
def test_q1_5_array(simulated_gains_red):
    """
    Checks that simulated_gains_red is a NumPy array of length 10,000.
    """
    assert isinstance(simulated_gains_red, np.ndarray), (
        f"Expected np.ndarray, got {type(simulated_gains_red)}."
    )
    expected_len = 10000
    actual_len = len(simulated_gains_red)
    assert actual_len == expected_len, (
        f"Expected simulated_gains_red to have length {expected_len}, "
        f"but got {actual_len}."
    )

@test_case(points=2, hidden=True)
def test_q1_5_values(simulated_gains_red):
    """
    Checks that all elements of simulated_gains_red are either integers or floats.
    """
    # checking if each element is int, np integer, float, or np float
    for i, val in enumerate(simulated_gains_red):
        if not isinstance(val, (int, np.integer, float, np.float64)):
            raise AssertionError(
                f"Element at index {i} is not an integer or float. Got type {type(val)}."
            )
