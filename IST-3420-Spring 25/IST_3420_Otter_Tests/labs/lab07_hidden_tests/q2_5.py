from otter.test_files import test_case

OK_FORMAT = False
name = "q2_5"
points = 11

@test_case(points=1, hidden=True)
def test_q2_5(test_option):
    valid_options = [1, 2, 3, 4]
    assert test_option in valid_options, f"test_option should be one of {valid_options}, but got {test_option}"
