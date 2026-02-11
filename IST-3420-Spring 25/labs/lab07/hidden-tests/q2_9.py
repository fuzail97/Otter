from otter.test_files import test_case
import numpy as np

OK_FORMAT = False
name = "q2_9"
points = 1.5

@test_case(points=1.5, hidden=True)
def test_q2_9(differences):
    """Check if differences is a NumPy array of length 5000"""
    assert isinstance(differences, np.ndarray), f"`differences` should be a NumPy array, but got {type(differences)}"
    assert len(differences) == 5000, f"`differences` should contain 5000 values, but got {len(differences)}"
