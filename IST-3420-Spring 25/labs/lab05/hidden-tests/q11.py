from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q11"
points = 3

@test_case(points=3, hidden=True)
def test_q11_number_cheese(ten_nachos, number_cheese):
    """
    check if number_cheese has the correct count of nachos with only cheese.
    """
    expected_cheese_count = np.count_nonzero(ten_nachos == 'cheese')

    assert number_cheese == expected_cheese_count, \
        f"Expected {expected_cheese_count}, but got {number_cheese}."
