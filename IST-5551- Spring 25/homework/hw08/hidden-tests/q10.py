from otter.test_files import test_case

import math

OK_FORMAT = False

name = "q10"
points = 1

@test_case(points=1, hidden=True)
def test_q10_correct(q10):
    
    assert q10 == "D", f"Incorrect answer: {q10}. The correct answer is D."