from otter.test_files import test_case

OK_FORMAT = False

name = "q1_7"
points = 4

@test_case(points=2, hidden=True)
def test_q1_7_win(dollar_bet_on_split):
    """
    Test cases for the winning pockets '5' and '6'.
    """
    assert dollar_bet_on_split('5') == 17, (
        f"Expected 17 for pocket '5', but got {dollar_bet_on_split('5')}."
    )
    assert dollar_bet_on_split('6') == 17, (
        f"Expected 17 for pocket '6', but got {dollar_bet_on_split('6')}."
    )

@test_case(points=2, hidden=True)
def test_q1_7_lose(dollar_bet_on_split):
    """
    Test cases for losing pockets '00' and '23'.
    """
    assert dollar_bet_on_split('00') == -1, (
        f"Expected -1 for pocket '00', but got {dollar_bet_on_split('00')}."
    )
    assert dollar_bet_on_split('23') == -1, (
        f"Expected -1 for pocket '23', but got {dollar_bet_on_split('23')}."
    )
