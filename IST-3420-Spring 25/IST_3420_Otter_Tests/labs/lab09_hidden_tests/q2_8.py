from otter.test_files import test_case

OK_FORMAT = False
name = "q2_8"
points = 1.25

@test_case(points=1.25, hidden=True)
def test_q2_8(q2_8):
    assert q2_8 == 1, "q2_8 must be 1."
