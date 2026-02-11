from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q13"
points = 4

@test_case(points=4, hidden=True)
def test_q1_3_value(num_non_vowels):
    """
    Check if num_non_vowels correctly counts non-vowel characters.
    """
    assert num_non_vowels("Go bears!") == 6, f"Expected 6, but got {num_non_vowels('Go bears!')}"
    assert num_non_vowels("Hello, World!") == 10, f"Expected 10, but got {num_non_vowels('Hello, World!')}"
    assert num_non_vowels("aeiou") == 0, f"Expected 0, but got {num_non_vowels('AEIOUaeiou')}"
