from otter.test_files import test_case

import math

OK_FORMAT = False

name = "q11"
points = 1

@test_case(points=1, hidden=True)
def test_q11_correct(q11):
    assert q11 == "4" or q11 == 4, f"Incorrect answer: {q11}. The correct answer is 4."
