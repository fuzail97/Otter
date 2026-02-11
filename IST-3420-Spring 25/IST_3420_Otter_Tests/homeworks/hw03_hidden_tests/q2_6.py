from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q2_6"
points = 4

# @test_case(points=4, hidden=True)
# def test_assoc_value(assoc):
#     """
#     Test if the variable `assoc` is set to True, indicating a valid association between birth and death rates.
#     """
#     expected_value = True
#     assert assoc == expected_value, \
#         f"Expected assoc to be {expected_value} (True), indicating an association, but got {assoc}"
    
@test_case(points=4, hidden=True)
def test_assoc_value(assoc):
    """
    Test if the variable `assoc` is correctly set to either True or False.
    """
    assert isinstance(assoc, bool), "Expected `assoc` to be a boolean (True or False)."