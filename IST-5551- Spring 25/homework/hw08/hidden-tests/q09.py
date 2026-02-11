from otter.test_files import test_case

import math

OK_FORMAT = False

name = "q09"
points = 1

@test_case(points=1, hidden=True)
def test_q09_correct(q09):
    
    assert q09 == "D", f"Incorrect answer: {q09}. The correct answer is D."