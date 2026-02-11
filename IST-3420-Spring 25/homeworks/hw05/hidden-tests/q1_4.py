from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_4"
points = 8

@test_case(points=4, hidden=True)
def test_q1_4_wins(cal_wins):
    """
    Check if cal_wins has the correct number of wins.
    """
    expected_wins = 6  
    assert cal_wins == expected_wins, \
        f"Expected {expected_wins} wins, but got {cal_wins}."

@test_case(points=4, hidden=True)
def test_q1_4_losses(cal_losses):
    """
    Check if cal_losses has the correct number of losses.
    """
    expected_losses = 7  
    assert cal_losses == expected_losses, \
        f"Expected {expected_losses} losses, but got {cal_losses}."
