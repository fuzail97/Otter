from otter.test_files import test_case

import math

OK_FORMAT = False

name = "q04"
points = 1

@test_case(points=1, hidden=True)
def test_q04_correct(q04):
    
    assert q04 == "D", f"Incorrect answer: {q04}. The correct answer is D."