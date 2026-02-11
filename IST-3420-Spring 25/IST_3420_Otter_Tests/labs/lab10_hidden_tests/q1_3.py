from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False
name = "q1_3"
points = 5

faithful = Table.read_table("faithful.csv")

# Check means and std devs 

@test_case(points=2, hidden=True)
def test_q1_3_stats(duration_mean, duration_std, wait_mean, wait_std):
    # True values
    d = faithful.column('duration')
    w = faithful.column('wait')
    true_dmean, true_dstd = np.mean(d), np.std(d)
    true_wmean, true_wstd = np.mean(w), np.std(w)
    # Compare with tolerance
    assert np.isclose(duration_mean, true_dmean, rtol=1e-3, atol=1e-6), \
        f"duration_mean is {duration_mean}, should be about {true_dmean:.5f}"
    assert np.isclose(duration_std,  true_dstd,  rtol=1e-3, atol=1e-6), \
        f"duration_std is {duration_std}, should be about {true_dstd:.5f}"
    assert np.isclose(wait_mean,     true_wmean, rtol=1e-3, atol=1e-6), \
        f"wait_mean is {wait_mean}, should be about {true_wmean:.5f}"
    assert np.isclose(wait_std,      true_wstd,  rtol=1e-3, atol=1e-6), \
        f"wait_std is {wait_std}, should be about {true_wstd:.5f}"


#Check standardized table 

@test_case(points=3, hidden=True)
def test_q1_3_table(faithful_standard, duration_mean, duration_std, wait_mean, wait_std):
    # Must be a Table with exactly two columns and same row‐count
    assert isinstance(faithful_standard, Table), "faithful_standard must be a Table."
    assert faithful_standard.num_columns == 2, "faithful_standard must have exactly two columns."
    assert faithful_standard.num_rows    == faithful.num_rows, (
        "faithful_standard must have the same number of rows as faithful."
    )

    # Compute the expected standardized arrays
    exp_dsu = (faithful.column("duration") - duration_mean) / duration_std
    exp_wsu = (faithful.column("wait")     - wait_mean)     / wait_std

    # Check each column in order regardless of its label
    col0 = faithful_standard.column(0)
    col1 = faithful_standard.column(1)
    assert np.allclose(col0, exp_dsu, rtol=1e-3, atol=1e-6), \
        "First column not standardized correctly."
    assert np.allclose(col1, exp_wsu, rtol=1e-3, atol=1e-6), \
        "Second column not standardized correctly."
