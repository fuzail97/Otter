from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q211"
points = 2

@test_case(points=2, hidden=True)
def test_q211(floor_of_pi):
    assert floor_of_pi == 3