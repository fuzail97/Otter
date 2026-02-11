from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q42"
points = 4

@test_case(points=4, hidden=True)
def test_q42_value(num_ceos_more_than_30_million_2):
   
    expected_value = 5
    assert num_ceos_more_than_30_million_2 == expected_value, \
        f"Expected {expected_value}, but got {num_ceos_more_than_30_million_2}"