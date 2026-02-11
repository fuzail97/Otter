from otter.test_files import test_case
import numpy as np
from datascience import Table

OK_FORMAT = False
name = "q2_1"
points = 5

faithful = Table.read_table("faithful.csv")
d = faithful.column("duration")
w = faithful.column("wait")
r = np.corrcoef(d, w)[0, 1]
duration_std = np.std(d)
wait_std = np.std(w)
_expected_slope = r * wait_std / duration_std

@test_case(points=5, hidden=True)
def test_q2_1(slope):
    assert np.isclose(slope, _expected_slope, atol=1e-3), (
        f"slope = {slope:.3f}, but should be approximately {_expected_slope:.3f} (±0.001)."
    )
