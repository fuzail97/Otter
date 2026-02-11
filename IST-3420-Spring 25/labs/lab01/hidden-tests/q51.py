from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q51"
points = 3

@test_case(points=3, hidden=True)
def test_q51_genghis_distance(genghis_distance_from_average_in):
    assert genghis_distance_from_average_in != ..., "genghis_distance_from_average_in is not assigned a value."
    assert round(genghis_distance_from_average_in, 3) == 1.5, \
        f"Expected 1.5, but got {round(genghis_distance_from_average_in, 3)}."