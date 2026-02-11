from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q15"
points = 3

@test_case(points=3, hidden=True)
def test_q15_wow_count(number_wow_reactions, ten_nachos_reactions):
    """
    Check if the count of 'Wow!' reactions is correct.
    """
    expected_count = np.count_nonzero(ten_nachos_reactions.column("Reactions") == "Wow!")
    
    assert number_wow_reactions == expected_count, \
        f"Expected {expected_count}, but got {number_wow_reactions}."
