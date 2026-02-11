from otter.test_files import test_case
import numpy as np
from datascience import Table, are

OK_FORMAT = False
name = "q5_1"
points = 5

_THRESHOLD = 3
_VAR_BELOW = "below_3_r"
_VAR_ABOVE = "above_3_r"



faithful = Table.read_table("faithful.csv")

@test_case(points=2.5, hidden=True)
def test_q5_1_below(below_3_r):
    """Correlation on points with duration < THRESHOLD."""
    # Select the subset
    sub = faithful.where("duration", are.below(_THRESHOLD))
    # Compute true correlation
    expected = np.corrcoef(sub.column("duration"), sub.column("wait"))[0, 1]
   
    assert isinstance(below_3_r, (float, np.floating)), (
        f"{_VAR_BELOW} must be a number."
    )
    assert np.isclose(below_3_r, expected, atol=1e-3), (
        f"{_VAR_BELOW} = {below_3_r:.3f}, but should be about {expected:.3f} "
        f"(±0.001)."
    )

@test_case(points=2.5, hidden=True)
def test_q5_1_above(above_3_r):
    """Correlation on points with duration > THRESHOLD."""
    sub = faithful.where("duration", are.above(_THRESHOLD))
    expected = np.corrcoef(sub.column("duration"), sub.column("wait"))[0, 1]
    assert isinstance(above_3_r, (float, np.floating)), (
        f"{_VAR_ABOVE} must be a number."
    )
    assert np.isclose(above_3_r, expected, atol=1e-3), (
        f"{_VAR_ABOVE} = {above_3_r:.3f}, but should be about {expected:.3f} "
        f"(±0.001)."
    )
