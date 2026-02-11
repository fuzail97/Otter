from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q43"
points = 4

@test_case(points=4, hidden=True)
def test_num_even_year_movies(num_even_year_movies):
    """
    Test if the number of movies released in even years is correct.
    """
    expected_value = 127
    assert num_even_year_movies == expected_value, \
        f"Expected {expected_value}, but got {num_even_year_movies}"