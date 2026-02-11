from otter.test_files import test_case
import pandas as pd

OK_FORMAT = False
name   = "Q04"
points = 3

@test_case(points=1.5, hidden=True)
def test_q04_types(n_rows, n_cols, ecom):
    assert isinstance(ecom, pd.DataFrame), "ecom must be a DataFrame"
    assert isinstance(n_rows, int), "n_rows must be an int"
    assert isinstance(n_cols, int), "n_cols must be an int"

@test_case(points=1.5, hidden=True)
def test_q04_values(n_rows, n_cols, ecom):
    r, c = ecom.shape
    assert n_rows == r, f"Expected n_rows {r}, got {n_rows}"
    assert n_cols == c, f"Expected n_cols {c}, got {n_cols}"
