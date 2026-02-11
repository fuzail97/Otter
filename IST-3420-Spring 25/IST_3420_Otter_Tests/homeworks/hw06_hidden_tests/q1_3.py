from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_3"
points = 4

@test_case(points=2, hidden=True)
def test_q1_3_ten_bets(ten_bets, wheel):
    """
    1) Checks that 'ten_bets' has the same columns as 'wheel'
       (just Pocket, Color, Winnings: Red).
    2) Ensures 'ten_bets' has exactly 10 rows.
    """
    # Only expect these three columns (no 'Winnings: Split'):
    expected_labels = {"Pocket", "Color", "Winnings: Red"}
    actual_labels = set(ten_bets.labels)

    assert actual_labels == expected_labels, (
        f"Expected columns {expected_labels}, got {actual_labels}."
    )

    # Checking 'ten_bets' has 10 rows
    expected_rows = 10
    actual_rows = ten_bets.num_rows
    assert actual_rows == expected_rows, (
        f"Expected 'ten_bets' to have {expected_rows} rows, got {actual_rows}."
    )

@test_case(points=2, hidden=True)
def test_q1_3_sum_bets(ten_bets, sum_bets):
    """
    Checks that 'sum_bets' is the sum of the 'Winnings: Red' column in 'ten_bets'.
    This is calculated dynamically.
    """
    expected_sum = sum(ten_bets.column("Winnings: Red"))
    assert sum_bets == expected_sum, (
        f"Expected sum_bets to be {expected_sum}, but got {sum_bets}."
    )
