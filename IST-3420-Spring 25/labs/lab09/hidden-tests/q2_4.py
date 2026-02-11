from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False
name = "q2_4"
points = 1.25

@test_case(points=1.25, hidden=True)
def test_q2_4_exact_elements(q2_4):
    assert isinstance(q2_4, (np.ndarray, list, tuple)), "q2_4 must be array-like."
    elems = list(q2_4)
    assert len(elems) == 2, "q2_4 must contain exactly two elements."
    assert set(elems) == {1, 4}, "q2_4 must contain only 1 and 4."
