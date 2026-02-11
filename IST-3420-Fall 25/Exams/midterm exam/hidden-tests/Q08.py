from otter.test_files import test_case
import pandas as pd
import numpy as np

OK_FORMAT = False
name   = "Q08"
points = 5

@test_case(points=1, hidden=True)
def test_q08_types(am, pm):
    assert isinstance(am, (int, np.integer)), "am must be an integer"
    assert isinstance(pm, (int, np.integer)), "pm must be an integer"
    assert am >= 0 and pm >= 0, "am/pm cannot be negative"

@test_case(points=2, hidden=True)
def test_q08_values(am, pm, ecom):
    assert isinstance(ecom, pd.DataFrame), "ecom must be a DataFrame"
    assert "AM or PM" in ecom.columns, "'AM or PM' column not found"

    vc = ecom["AM or PM"].value_counts()
    true_am = int(vc.get("AM", 0))
    true_pm = int(vc.get("PM", 0))

    assert int(am) == true_am, f"AM count mismatch: expected {true_am}, got {am}"
    assert int(pm) == true_pm, f"PM count mismatch: expected {true_pm}, got {pm}"

@test_case(points=2, hidden=True)
def test_q08_series_optional(am_pm, ecom):
    # If am_pm is provided, validate it matches value_counts
    if isinstance(am_pm, pd.Series):
        vc = ecom["AM or PM"].value_counts()
        # Compare as dicts for robustness
        assert dict(am_pm) == dict(vc), "am_pm Series does not match value_counts()"
