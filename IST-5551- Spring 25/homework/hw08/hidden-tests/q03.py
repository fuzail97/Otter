from otter.test_files import test_case

import math

OK_FORMAT = False

name = "q03"
points = 1

@test_case(points=1, hidden=True)
def test_q03_correct(q03):
    
    assert q03 == "D", f"Incorrect answer: {q03}. The correct answer is D."