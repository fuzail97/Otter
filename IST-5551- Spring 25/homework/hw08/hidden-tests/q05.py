from otter.test_files import test_case

import math

OK_FORMAT = False

name = "q05"
points = 1

@test_case(points=1, hidden=True)
def test_q05_correct(q05):
   
    assert q05 == "D", f"Incorrect answer: {q05}. The correct answer is D."