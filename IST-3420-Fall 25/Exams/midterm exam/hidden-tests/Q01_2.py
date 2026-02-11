from otter.test_files import test_case
import pandas as pd

OK_FORMAT = False
name   = "Q01_2"
points = 1.5

@test_case(points=0.5, hidden=True)
def test_q01_2_type_shape(first_3, ecom):
    assert isinstance(first_3, pd.DataFrame), f"first_3 must be a DataFrame, got {type(first_3)}"
    assert len(first_3) == 3, f"first_3 must have 3 rows, got {len(first_3)}"
    assert list(first_3.columns) == list(ecom.columns), "first_3 must retain the same columns as ecom"

@test_case(points=1, hidden=True)
def test_q01_2_content(first_3, ecom):
    exp = ecom.head(3)

    # Enforce same index order and same column order
    pd.testing.assert_index_equal(first_3.index, exp.index, obj="row index")
    pd.testing.assert_index_equal(first_3.columns, exp.columns, obj="columns")

    # Spot-check a few cells to confirm actual head content (less brittle than full DF compare)
    cols_to_check = list(exp.columns[:3])  # first 3 columns (adjust if needed)
    rows_to_check = [i for i in [0, 1, 2] if i in exp.index]

    for r in rows_to_check:
        for c in cols_to_check:
            lv = first_3.loc[r, c]
            ev = exp.loc[r, c]
            same = (pd.isna(lv) and pd.isna(ev)) or (lv == ev)
            assert same, f"Mismatch at row {r}, column '{c}': got {lv!r}, expected {ev!r}"
