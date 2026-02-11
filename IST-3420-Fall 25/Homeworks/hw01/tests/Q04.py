from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "Q04"
points = 1 

@test_case(points=0.25, hidden=True)
def test_q04_durian_present(fruits):
    """
    Test if 'durian' was added to the fruits list.
    """
    assert "durian" in fruits, "The fruit 'durian' was not found in the list."

@test_case(points=0.75, hidden=True)
def test_q04_durian_position(fruits):
    """
    Test if 'durian' is at the second position (index 1).
    """
    assert len(fruits) > 1 and fruits[1] == "durian", \
        "The fruit 'durian' is in the list, but it is not at the second position (index 1)."