from otter.test_files import test_case

OK_FORMAT = False

name = "q3_1"
points = 2

@test_case(points=2, hidden=True)
def test_q3_1(q3_1):
    assert q3_1 == True, f"Expected q3_1 to be True, but got {q3_1}"
