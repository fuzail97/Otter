from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q111"
points = 4

@test_case(points=4, hidden=True)
def test_new_word(new_word):
    """
    Test if the variable `new_word` correctly transforms 'hitchhiker' into 'matchmaker' using replace().
    """
    expected_word = 'matchmaker'
    assert new_word == expected_word, f"Expected `{expected_word}`, but got `{new_word}`"