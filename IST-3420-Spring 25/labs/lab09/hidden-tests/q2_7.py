from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False
name = "q2_7"
points = 1.25

@test_case(points=1.25, hidden=True)
def test_q2_7(pop_vs_sample):
    assert isinstance(pop_vs_sample, (np.ndarray, list, tuple)), "pop_vs_sample must be array-like."
    vals = list(pop_vs_sample)
    assert len(vals) == 2, "pop_vs_sample must contain exactly two elements."
    assert set(vals) == {3, 4}, "pop_vs_sample must contain only 3 and 4."
