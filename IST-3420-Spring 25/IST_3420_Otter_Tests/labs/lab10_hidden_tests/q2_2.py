from otter.test_files import test_case
import numpy as np
from datascience import Table

OK_FORMAT = False
name = "q2_2"
points = 5

faithful = Table.read_table("faithful.csv")
d = faithful.column("duration")
w = faithful.column("wait")
duration_mean = np.mean(d)
wait_mean = np.mean(w)
r = np.corrcoef(d, w)[0, 1]
_expected_slope = r * np.std(w) / np.std(d)
_expected_intercept = wait_mean - duration_mean * _expected_slope

@test_case(points=5, hidden=True)
def test_q2_2(intercept):
    assert np.isclose(intercept, _expected_intercept, atol=1e-3), (
        f"intercept = {intercept:.3f}, but should be approximately "
        f"{_expected_intercept:.3f} (±0.001)."
    )
