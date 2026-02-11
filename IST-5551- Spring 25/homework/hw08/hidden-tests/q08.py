from otter.test_files import test_case

import math

OK_FORMAT = False

name = "q08"
points = 1

@test_case(points=1, hidden=True)
def test_q08_correct(q08):
    
    assert q08 == "D", f"Incorrect answer: {q08}. The correct answer is D."