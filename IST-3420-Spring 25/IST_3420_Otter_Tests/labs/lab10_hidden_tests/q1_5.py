from otter.test_files import test_case
import numpy as np

OK_FORMAT = False
name = "q1_5"
points = 5

@test_case(points=5, hidden=True)
def test_q1_5(correlation):
    assert correlation == 3, \
        f"correlation = {correlation}; it should be 3 (closest to +1)."
