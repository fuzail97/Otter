from otter.test_files import test_case
import pandas as pd

OK_FORMAT = False
name   = "Q11"
points = 5

CARD = 4926535242672853  

@test_case(points=1, hidden=True)
def test_q11_type(email):
    assert isinstance(email, (pd.Series, str)), "email must be a pandas Series or a string"
    if isinstance(email, pd.Series):
        assert len(email) >= 1, "email Series must have at least one value"

@test_case(points=4, hidden=True)
def test_q11_value(email, ecom):
    assert "Credit Card" in ecom.columns and "Email" in ecom.columns, \
        "'Credit Card' or 'Email' column missing"

    expected_series = ecom.loc[ecom["Credit Card"] == CARD, "Email"]
    assert len(expected_series) >= 1, "No rows found for the given credit card"

    expected_first = str(expected_series.iloc[0])

    if isinstance(email, pd.Series):
        got_first = str(email.iloc[0])
        assert got_first == expected_first, f"Expected {expected_first}, got {got_first}"
    else:
        assert email == expected_first, f"Expected {expected_first}, got {email}"
