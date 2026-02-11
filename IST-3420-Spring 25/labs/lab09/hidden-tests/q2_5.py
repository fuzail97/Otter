from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False
name = "q2_5"
points = 1.25

@test_case(points=1.25, hidden=True)
def test_q2_5(q2_5):
    assert isinstance(q2_5, (np.ndarray, list, tuple)), "q2_5 must be array-like."
    vals = list(q2_5)
    assert len(vals) == 2, "q2_5 must contain exactly two elements."
    assert set(vals) == {1, 3}, "q2_5 must contain only 1 and 3."
