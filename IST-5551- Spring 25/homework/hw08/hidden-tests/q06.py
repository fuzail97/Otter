from otter.test_files import test_case

import math

OK_FORMAT = False

name = "q06"
points = 1

@test_case(points=1, hidden=True)
def test_q06_correct(q06):
    
    assert q06 == "D", f"Incorrect answer: {q06}. The correct answer is D."