from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q23"
points = 4

@test_case(points=1, hidden=True)
def test_q23_type(mark_hurd_pay):
    """
    Test if mark_hurd_pay is of type float or int.
    """
    assert isinstance(mark_hurd_pay, (float, int)), "mark_hurd_pay should be of type float or int."

@test_case(points=3, hidden=True)
def test_q23_value(mark_hurd_pay):
    """
    Test if mark_hurd_pay correctly converts and scales the extracted value.
    """
    expected_value = 53250000.0  
    assert mark_hurd_pay == expected_value, f"Expected {expected_value}, but got {mark_hurd_pay}"
