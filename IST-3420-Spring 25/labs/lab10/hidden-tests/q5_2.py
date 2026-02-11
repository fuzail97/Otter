from otter.test_files import test_case
import numpy as np
from datascience import Table, are

OK_FORMAT = False
name = "q5_2"
points = 5

# You can adjust these if you want to test different durations in future
_THRESHOLD = 3
_BELOW_DURATIONS = [1, 3]
_ABOVE_DURATIONS = [3, 6]

@test_case(points=2.5, hidden=True)
def test_q5_2_below(wait_below_3, below_3_r):
    """Q5.2: wait_below_3 should use the regression line for duration < 3."""
    faithful = Table.read_table("faithful.csv")
    sub = faithful.where("duration", are.below(_THRESHOLD))
    x = sub.column("duration")
    y = sub.column("wait")
    # compute slope & intercept dynamically
    slope = below_3_r * np.std(y) / np.std(x)
    intercept = np.mean(y) - slope * np.mean(x)

    # check predictions at the chosen durations
    student = [wait_below_3(d) for d in _BELOW_DURATIONS]
    expected = [slope * d + intercept for d in _BELOW_DURATIONS]
    assert np.allclose(student, expected, atol=1e-6), (
        f"wait_below_3 results {student} do not match expected {expected}."
    )

@test_case(points=2.5, hidden=True)
def test_q5_2_above(wait_above_3, above_3_r):
    """Q5.2: wait_above_3 should use the regression line for duration > 3."""
    faithful = Table.read_table("faithful.csv")
    sub = faithful.where("duration", are.above(_THRESHOLD))
    x = sub.column("duration")
    y = sub.column("wait")
    slope = above_3_r * np.std(y) / np.std(x)
    intercept = np.mean(y) - slope * np.mean(x)

    student = [wait_above_3(d) for d in _ABOVE_DURATIONS]
    expected = [slope * d + intercept for d in _ABOVE_DURATIONS]
    assert np.allclose(student, expected, atol=1e-6), (
        f"wait_above_3 results {student} do not match expected {expected}."
    )
