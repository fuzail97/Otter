from otter.test_files import test_case
import pandas as pd
import numpy as np

OK_FORMAT = False
name   = "Q07"
points = 5

@test_case(points=2, hidden=True)
def test_q07_type(n_lawyer):
    assert isinstance(n_lawyer, (int, np.integer)) or isinstance(n_lawyer, pd.Series), \
        "n_lawyer must be an integer or a pandas Series"
    if isinstance(n_lawyer, pd.Series):
        assert len(n_lawyer) >= 1, "n_lawyer Series must have at least one value"

@test_case(points=3, hidden=True)
def test_q07_value(n_lawyer, ecom):
    assert "Job" in ecom.columns, "'Job' column not found"

    true_count = int((ecom["Job"] == "Lawyer").sum())

    if isinstance(n_lawyer, (int, np.integer)):
        assert int(n_lawyer) == true_count, f"Incorrect count: expected {true_count}, got {n_lawyer}"
    else:
        # Series path: allow per-column count; use the first value
        got = int(n_lawyer.iloc[0])
        assert got == true_count, f"Incorrect count: expected {true_count}, got {got}"
