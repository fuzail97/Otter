from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_8"
points = 4

@test_case(points=2, hidden=True)
def test_q1_8_labels(wheel):
    """
    Check that the column 'Winnings: Split' has been added to the wheel table.
    """
    expected_label = "Winnings: Split"
    actual_labels = set(wheel.labels)
    assert expected_label in actual_labels, (
        f"Expected column '{expected_label}' to be present, but got columns {actual_labels}."
    )

@test_case(points=2, hidden=True)
def test_q1_8_values(wheel):
    """
    Check that the 'Winnings: Split' column has correct values.
    """
    # Checking the values for pockets '5', '6', and other pockets
    pockets = wheel.column("Pocket")
    split_winnings = wheel.column("Winnings: Split")

    # Checking the values for '5' and '6' (should be 17)
    for pocket, value in zip(pockets, split_winnings):
        if pocket in ["5", "6"]:
            assert value == 17, f"Expected 17 for pocket {pocket}, but got {value}."
        else:
            assert value == -1, f"Expected -1 for pocket {pocket}, but got {value}."
