from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q131"
points = 4

@test_case(points=1, hidden=True)
def test_sentence_length_type(sentence_length):
    """
    Test if `sentence_length` is an integer or numpy.int64.
    """
    assert isinstance(sentence_length, (int, np.int64)), f"Expected `sentence_length` to be an integer or numpy.int64, but got {type(sentence_length)}"

@test_case(points=3, hidden=True)
def test_sentence_length_value(sentence_length, a_very_long_sentence):
    """
    Test if `sentence_length` correctly counts the number of characters, including spaces and punctuation.
    """
    expected_length = len(a_very_long_sentence)
    assert sentence_length == expected_length, f"Expected sentence length to be {expected_length}, but got {sentence_length}"
