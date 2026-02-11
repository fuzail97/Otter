from otter.test_files import test_case

OK_FORMAT = False

name = "q1_6"
points = 4

@test_case(points=4, hidden=True)
def test_q1_6_bool(loss_more_than_50):
    """
    Checks that the value of loss_more_than_50 is a boolean (True or False).
    """
    assert isinstance(loss_more_than_50, bool), (
        f"Expected a boolean value (True or False), but got {type(loss_more_than_50)}."
    )
