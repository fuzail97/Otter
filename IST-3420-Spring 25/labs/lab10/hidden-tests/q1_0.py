from otter.test_files import test_case
import numpy as np

OK_FORMAT = False
name = "q1_0"
points = 5

@test_case(points=5, hidden=True)
def test_q1_0(least_squares_order):
    assert isinstance(least_squares_order, np.ndarray), (
        "least_squares_order should be a NumPy array."
    )
    expected = np.array([4, 1, 3, 2])
    assert np.array_equal(least_squares_order, expected), (
        "least_squares_order does not match the required order [4, 1, 3, 2]."
    )
