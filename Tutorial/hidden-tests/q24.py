from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q24"
points = 4

@test_case(points=2, hidden=True)
def test_q24_type(convert_pay_string_to_number):
    """
    Test if convert_pay_string_to_number returns a float.
    """
    result = convert_pay_string_to_number("$100 ")
    assert isinstance(result, (float, int)), "The function should return a float or int."

@test_case(points=2, hidden=True)
def test_q24_value(convert_pay_string_to_number):
    """
    Test if convert_pay_string_to_number correctly converts pay strings to numbers.
    """
    assert convert_pay_string_to_number("$100 ") == 100000000.0, \
        f"Expected 100000000.0, but got {convert_pay_string_to_number('$100 ')}"

    assert convert_pay_string_to_number("$23 ") == 23000000.0, \
        f"Expected 23000000.0, but got {convert_pay_string_to_number('$23 ')}"