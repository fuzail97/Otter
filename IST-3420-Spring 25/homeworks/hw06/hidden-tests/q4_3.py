from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q4_3"
points = 5

@test_case(points=2, hidden=True)
def test_q4_3_type(deck_simulation_and_statistic, deck_model_probabilities):
    """
    Checks that deck_simulation_and_statistic(13, deck_model_probabilities) returns
    an int or float (not None).
    """
    face_count = deck_simulation_and_statistic(13, deck_model_probabilities)
    assert face_count is not None, (
        "deck_simulation_and_statistic returned None instead of a numeric value."
    )
    valid_types = (int, float, np.integer, np.floating)
    assert isinstance(face_count, valid_types), (
        f"Expected an int or float for the number of face cards, but got {type(face_count)}."
    )

@test_case(points=3, hidden=True)
def test_q4_3_bounds(deck_simulation_and_statistic, deck_model_probabilities):
    """
    Checks that the returned numeric value is between 0 and 13 inclusive.
    """
    face_count = deck_simulation_and_statistic(13, deck_model_probabilities)
    assert 0 <= face_count <= 13, (
        f"Number of face cards must be between 0 and 13, but got {face_count}."
    )
