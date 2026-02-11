from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "Q01"
points = 1

@test_case(points=1, hidden=True)
def test_q01_fruits_list(fruits):
    """
    Test if the 'fruits' list is created correctly.
    """
    assert isinstance(fruits, list), "'fruits' should be a list."
    
    expected_list = ["apple", "banana", "orange", "grape", "strawberry"]
    assert fruits == expected_list, \
        f"The 'fruits' list is not correct. Expected {expected_list}, but got {fruits}."