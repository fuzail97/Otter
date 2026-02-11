from otter.test_files import test_case
import pandas as pd
import numpy as np

OK_FORMAT = False
name   = "Q06"
points = 5

@test_case(points=2, hidden=True)
def test_q06_type(en_count):
    assert isinstance(en_count, (int, np.integer)), "en_count must be an integer"
    assert en_count >= 0, "en_count cannot be negative"

@test_case(points=3, hidden=True)
def test_q06_value(en_count, ecom):
    assert isinstance(ecom, pd.DataFrame), "ecom must be a DataFrame"
    assert "Language" in ecom.columns, "'Language' column not found"

    true_count = int((ecom["Language"] == "en").sum())
    assert int(en_count) == true_count, f"Incorrect count: expected {true_count}, got {en_count}"

    