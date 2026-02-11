from otter.test_files import test_case
import pandas as pd
import numpy as np

OK_FORMAT = False
name   = "Q10"
points = 5

@test_case(points=1, hidden=True)
def test_q10_type(price):
    # Accept a one-element Series or a numeric scalar (int/float, numpy or Python)
    assert isinstance(price, (pd.Series, float, int, np.floating, np.integer)), \
        "price must be a pandas Series or numeric scalar"
    if isinstance(price, pd.Series):
        assert len(price) >= 1, "price Series must contain at least one value"

@test_case(points=4, hidden=True)
def test_q10_value(price, ecom):
    assert "Lot" in ecom.columns and "Purchase Price" in ecom.columns, \
        "'Lot' or 'Purchase Price' column missing"

    expected_series = ecom.loc[ecom["Lot"] == "90 WT", "Purchase Price"]
    assert len(expected_series) >= 1, "No rows found for Lot == '90 WT'"

    # Optional strictness: uncomment to require a unique match
    # assert len(expected_series) == 1, "Expected exactly one row for Lot == '90 WT'"

    expected_first = float(expected_series.iloc[0])

    if isinstance(price, pd.Series):
        got_first = float(price.iloc[0])
        assert abs(got_first - expected_first) <= 1e-9, \
            f"Expected first price {expected_first}, got {got_first}"
    else:
        assert abs(float(price) - expected_first) <= 1e-9, \
            f"Expected price {expected_first}, got {price}"
