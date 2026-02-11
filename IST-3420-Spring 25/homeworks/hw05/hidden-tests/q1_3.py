from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_3"
points = 5

@test_case(points=5, hidden=True)
def test_q1_3_cal_lost(final_scores, did_cal_lose):
    """
    Check if did_cal_lose correctly identifies a lost game.
    """
    assert did_cal_lose(final_scores.row(1)) == True, \
        f"Expected True, but got {did_cal_lose(final_scores.row(1))}"
