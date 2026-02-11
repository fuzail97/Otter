from otter.test_files import test_case

OK_FORMAT = False
name = "q2_10"
points = 1

@test_case(points=1, hidden=True)
def test_q2_10(empirical_p):
    """Check if the empirical p-value is less than 0.05"""
    assert empirical_p < 0.05, f"Expected empirical_p < 0.05, but got {empirical_p}"
