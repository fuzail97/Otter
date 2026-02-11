from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_1"
points = 2  


@test_case(points=2, hidden=True)
def test_q1_1_correctness(sum_scores):
    """
    Dynamically test that `sum_scores` computes the correct total.
    """
    inputs = [(12, 0.3, 0.6, 0.1), (-2, 3, 5, -10), (4, 4, 4, 4)]
    expected_outputs = [13, -4, 16]

    for (a, b, c, d), expected in zip(inputs, expected_outputs):
        actual = sum_scores(a, b, c, d)
        assert math.isclose(actual, expected, rel_tol=1e-5), \
            f"For inputs ({a}, {b}, {c}, {d}), expected {expected} but got {actual}"

