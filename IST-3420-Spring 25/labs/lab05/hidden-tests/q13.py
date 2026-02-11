from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q13"
points = 3

@test_case(points=3, hidden=True)
def test_q13_nacho_reaction(nacho_reaction):
    """
    Check if nacho_reaction function returns correct values for different nacho types.
    """
    test_cases = {
        "cheese": "Cheesy!",
        "salsa": "Spicy!",
        "both": "Wow!",
        "neither": "Meh."
    }
    
    for nacho_type, expected_reaction in test_cases.items():
        actual_reaction = nacho_reaction(nacho_type)
        assert actual_reaction == expected_reaction, \
            f"For '{nacho_type}', expected '{expected_reaction}', but got '{actual_reaction}'."
