from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q4_1"
points = 3

@test_case(points=3, hidden=True)
def test_q4_1_probabilities(deck_model_probabilities):
    """
    Check that the probabilities are correctly calculated.
    """
    expected_face_card_probability = 4 / 13
    expected_numbered_card_probability = 9 / 13

    assert np.isclose(deck_model_probabilities[0], expected_face_card_probability, atol=1e-5), (
        f"Expected face card probability {expected_face_card_probability}, but got {deck_model_probabilities[0]}"
    )
    assert np.isclose(deck_model_probabilities[1], expected_numbered_card_probability, atol=1e-5), (
        f"Expected numbered card probability {expected_numbered_card_probability}, but got {deck_model_probabilities[1]}"
    )
