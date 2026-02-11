from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False


name = "q4_1_1"
points = 3 

@test_case(points=1, hidden=True)
def test_q4_1_1_num_avenues_away(num_avenues_away):
    
    assert num_avenues_away != ..., "num_avenues_away is not assigned a value."
    assert num_avenues_away == 3, f"Expected 3, but got {num_avenues_away}."

@test_case(points=2, hidden=True)
def test_q4_1_1_manhattan_distance(manhattan_distance):
    
    assert manhattan_distance == 1462, f"Expected 1462, but got {manhattan_distance}."