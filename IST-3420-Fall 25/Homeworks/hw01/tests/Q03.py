from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "Q03"
points = 1 

@test_case(points=0.25, hidden=True)
def test_q03_mango_present(fruits):
    """
    Test if 'mango' was added to the fruits list.
    """
    assert "mango" in fruits, "The fruit 'mango' was not found in the list."

@test_case(points=0.75, hidden=True)
def test_q03_mango_at_end(fruits):
    """
    Test if 'mango' is at the end of the list.
    """
    assert len(fruits) > 0 and fruits[-1] == "mango", \
        "The fruit 'mango' is in the list, but it is not at the end."