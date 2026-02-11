from otter.test_files import test_case
import numpy as np

OK_FORMAT = False
name = "q2_7"
points = 1.5

@test_case(points=1.5, hidden=True)
def test_q2_7(find_test_stat, bakers):
    """Test if find_test_stat correctly computes the observed test statistic"""
    expected = 0.8482142857142857
    result = find_test_stat(bakers, "won", "star baker awards")
    assert np.isclose(result, expected, atol=1e-5), f"Expected value close to {expected}, but got {result}"
