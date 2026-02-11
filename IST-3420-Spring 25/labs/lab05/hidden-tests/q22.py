from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q22"
points = 4

@test_case(points=4, hidden=True)

def test_q22_lower_bound(num_different):
    """
    Test if num_different is greater than 8000.
    """
    assert num_different > 8000, f"Expected num_different to be greater than 8000, but got {num_different}"