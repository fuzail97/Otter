from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "Q02"
points = 1

@test_case(points=0.5, hidden=True)
def test_q02_first_fruit(first_fruit):
    """
    Test if 'first_fruit' has the correct value.
    """
    expected_value = "apple"
    assert first_fruit == expected_value, \
        f"Expected first_fruit to be '{expected_value}', but got '{first_fruit}'."

@test_case(points=0.5, hidden=True)
def test_q02_last_fruit(last_fruit):
    """
    Test if 'last_fruit' has the correct value.
    """
    expected_value = "strawberry"
    assert last_fruit == expected_value, \
        f"Expected last_fruit to be '{expected_value}', but got '{last_fruit}'."