from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q14"
points = 4

@test_case(points=2, hidden=True)
def test_q14_structure(ten_nachos_reactions):
    """
    Check if 'ten_nachos_reactions' has the correct column labels.
    """
    expected_labels = {"Nachos", "Reactions"}
    assert set(ten_nachos_reactions.labels) == expected_labels, \
        f"Expected columns {expected_labels}, but got {set(ten_nachos_reactions.labels)}."

@test_case(points=2, hidden=True)
def test_q14_sample_values(ten_nachos_reactions):
    """
    Check if specific nacho types have the correct corresponding reactions.
    """
    expected_mappings = {
        "cheese": "Cheesy!",
        "salsa": "Spicy!",
        "both": "Wow!",
        "neither": "Meh."
    }
    
    for nacho_type, expected_reaction in expected_mappings.items():
        actual_reaction = ten_nachos_reactions.where("Nachos", nacho_type).column("Reactions").item(0)
        assert actual_reaction == expected_reaction, \
            f"For '{nacho_type}', expected '{expected_reaction}', but got '{actual_reaction}'."