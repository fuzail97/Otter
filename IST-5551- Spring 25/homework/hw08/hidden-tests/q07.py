from otter.test_files import test_case

import math

OK_FORMAT = False

name = "q07"
points = 1

@test_case(points=1, hidden=True)
def test_q07_correct(q07):
    
    assert q07 == "D", f"Incorrect answer: {q07}. The correct answer is D."