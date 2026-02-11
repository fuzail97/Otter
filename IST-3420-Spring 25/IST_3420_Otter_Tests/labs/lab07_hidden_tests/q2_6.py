from otter.test_files import test_case
import numpy as np

OK_FORMAT = False
name = "q2_6"
points = 1

@test_case(points=1, hidden=True)
def test_q2_6(observed_difference):
    expected_value = 0.8482142857142857
    assert np.isclose(observed_difference, expected_value, atol=1e-4), \
        f"Expected value close to {expected_value}, but got {observed_difference}"
