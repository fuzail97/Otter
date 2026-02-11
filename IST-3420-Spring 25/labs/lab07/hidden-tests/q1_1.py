from otter.test_files import test_case

OK_FORMAT = False
name = "q1_1"
points = 1

@test_case(points=1, hidden=False)
def test_ab_test_order(ab_test_order):
    """Check that ab_test_order contains the correct sequence of A/B test steps"""
    expected = [5, 1, 3, 2, 4, 6]
    assert list(ab_test_order) == expected, f"Expected {expected}, but got {list(ab_test_order)}"
