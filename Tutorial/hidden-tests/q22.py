from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q22"
points = 4

@test_case(points=1, hidden=True)
def test_q22_type(mark_hurd_pay_string):
    """
    Test if mark_hurd_pay_string is of type string.
    """
    assert isinstance(mark_hurd_pay_string, str), "mark_hurd_pay_string should be of type str."

@test_case(points=3, hidden=True)
def test_q22_value(mark_hurd_pay_string):
    """
    Test if mark_hurd_pay_string correctly extracts the first value from the 'Total Pay' column.
    """
    expected_value = "$53.25 "  
    assert mark_hurd_pay_string == expected_value, f"Expected '{expected_value}', but got '{mark_hurd_pay_string}'"

