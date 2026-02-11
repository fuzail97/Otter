from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q4_4"
points = 5

@test_case(points=2, hidden=True)
def test_q4_4_length(deck_statistics, repetitions):
    """
    Checks that the length of deck_statistics matches repetitions.
    """
    expected_length = repetitions
    actual_length = len(deck_statistics)
    assert actual_length == expected_length, (
        f"Expected deck_statistics to have length {expected_length}, but got {actual_length}."
    )

@test_case(points=3, hidden=True)
def test_q4_4_range(deck_statistics):
    """
    Checks that every element in deck_statistics is between 0 and 13.
    """
    assert all(0 <= k <= 13 for k in deck_statistics), (
        "Some elements in deck_statistics are out of the valid range [0, 13]."
    )
