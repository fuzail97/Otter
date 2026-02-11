from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q21"
points = 4



@test_case(points=4, hidden=True)

def test_q21_longer_than_five(longer_than_five, p_and_p_words):
    """
    Check if the count of words longer than five letters is correct.
    """
    expected_count = sum(len(word) > 5 for word in p_and_p_words)
    
    assert longer_than_five == expected_count, \
        f"Expected {expected_count}, but got {longer_than_five}."
