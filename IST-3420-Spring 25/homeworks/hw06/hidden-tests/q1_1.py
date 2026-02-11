
from otter.test_files import test_case

OK_FORMAT = False

name = "q1_1"
points = 4

@test_case(points=4, hidden=True)
def test_q1_1_value(dollar_bet_on_red):
    """
    Check that dollar_bet_on_red returns 1 for 'red' and -1 otherwise.
    """
    assert dollar_bet_on_red("green") == -1, f"Expected -1 for 'green', got {dollar_bet_on_red('green')}"
    assert dollar_bet_on_red("black") == -1, f"Expected -1 for 'black', got {dollar_bet_on_red('black')}"
    assert dollar_bet_on_red("red") == 1, f"Expected 1 for 'red', got {dollar_bet_on_red('red')}"



