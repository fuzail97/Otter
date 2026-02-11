from otter.test_files import test_case

import math

OK_FORMAT = False

name = "q01"
points = 1

@test_case(points=1, hidden=True)
def test_q01_correct(q01):
    
    assert q01 == "D", f"Incorrect answer: {q01}. The correct answer is D."