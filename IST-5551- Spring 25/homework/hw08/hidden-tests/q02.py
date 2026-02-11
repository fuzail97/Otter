from otter.test_files import test_case

import math

OK_FORMAT = False

name = "q02"
points = 1

@test_case(points=1, hidden=True)
def test_q02_correct(q02):
   
    assert q02 == "D", f"Incorrect answer: {q02}. The correct answer is D."