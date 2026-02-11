from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_7"
points = 4

@test_case(points=4, hidden=True)
def test_q1_7_high_pter(highPTER):
    """
    Test if `highPTER` correctly identifies if PTER rates were high during the Great Recession (2008-2011).
    """
    assert isinstance(highPTER, bool), "The variable `highPTER` should be a boolean value (True or False)."
    assert highPTER == True, "The `highPTER` value should be True since PTER rates were high during 2008-2011."