from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "Q05"
points = 1 # You can adjust this value

@test_case(points=1, hidden=True)
def test_q05_orange_removed(fruits):
    """
    Test if 'orange' was removed from the list correctly.
    """
    assert "orange" not in fruits, "The fruit 'orange' was not removed from the list."
    