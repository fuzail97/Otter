from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_2"
points = 4

@test_case(points=2, hidden=True)
def test_q1_2_label(wheel):
    """
    Checks that wheel's third column is labeled 'Winnings: Red'.
    """
    # Ensuring the third column is 'Winnings: Red'
    expected_label = "Winnings: Red"
    actual_label = wheel.labels[2]
    assert actual_label == expected_label, (
        f"Expected the third column label to be '{expected_label}', but got '{actual_label}'."
    )

@test_case(points=2, hidden=True)
def test_q1_2_values(wheel, dollar_bet_on_red):
    """
    Checks that the values in the 'Winnings: Red' column match
    applying dollar_bet_on_red to the 'Color' column.
    """
    # Applying dollar_bet_on_red to the 'Color' column
    expected = wheel.apply(dollar_bet_on_red, "Color")
    actual = wheel.column("Winnings: Red")
    assert np.array_equal(expected, actual), (
        "The values in 'Winnings: Red' do not match the expected output.\n"
        f"Expected first 5: {expected[:5]}, got {actual[:5]}."
    )
