from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q12"
points = 3

@test_case(points=3, hidden=True)
def test_q12_say_please(number_cheese, say_please):
    """
    Check if say_please is correctly assigned based on the number of 'cheese' nachos.
    """
    expected_value = "More please" if number_cheese < 5 else "?"
    
    assert say_please == expected_value, \
        f"Expected '{expected_value}', but got '{say_please}'."