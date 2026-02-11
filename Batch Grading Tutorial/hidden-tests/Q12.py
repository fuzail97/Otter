from otter.test_files import test_case
import pandas as pd

OK_FORMAT = False
name   = "Q12"
points = 5

@test_case(points=1, hidden=True)
def test_q12_type(amex_95):
    assert isinstance(amex_95, (int, pd.Series)), "amex_95 must be an int or pandas Series"
    if isinstance(amex_95, pd.Series):
        assert len(amex_95) >= 1, "amex_95 Series must not be empty"

@test_case(points=4, hidden=True)
def test_q12_value(amex_95, ecom):
    assert "CC Provider" in ecom.columns and "Purchase Price" in ecom.columns, \
        "'CC Provider' or 'Purchase Price' column missing"

    mask = (ecom["CC Provider"] == "American Express") & (ecom["Purchase Price"] > 95)
    true_count = int(mask.sum())

    if isinstance(amex_95, int):
        assert amex_95 == true_count, f"Expected {true_count}, got {amex_95}"
    else:
        # Series path (per-column counts)
        assert amex_95.nunique() == 1, "Counts differ across columns; expected same filtered row count"
        got = int(amex_95.iloc[0])
        assert got == true_count, f"Expected {true_count}, got {got}"
