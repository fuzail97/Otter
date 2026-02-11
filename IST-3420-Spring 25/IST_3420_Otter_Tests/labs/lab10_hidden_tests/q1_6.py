from otter.test_files import test_case
import numpy as np

OK_FORMAT = False
name = "q1_6"
points = 5

@test_case(points=5, hidden=True)
def test_q1_6(r):
    expected = 0.9008111691683218   
    assert np.isclose(r, expected, atol=1e-3), (
        f"r = {r:.3f}, but should be approximately {expected:.3f} (±0.001)."
    )