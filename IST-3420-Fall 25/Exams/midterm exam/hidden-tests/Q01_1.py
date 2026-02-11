from otter.test_files import test_case
import pandas as pd

OK_FORMAT = False
name   = "Q01_1"
points = 1.5

@test_case(points=0.5, hidden=True)
def test_q01_1_type_shape(first_5, ecom):
    assert isinstance(first_5, pd.DataFrame), f"first_5 must be a DataFrame, got {type(first_5)}"
    assert len(first_5) == 5, f"first_5 must have 5 rows, got {len(first_5)}"
   

@test_case(points=1, hidden=True)
def test_q01_1_content(first_5, ecom):
    exp = ecom.head(5)

    # Require the same index order and column order
    pd.testing.assert_index_equal(first_5.index, exp.index, obj="row index")
    pd.testing.assert_index_equal(first_5.columns, exp.columns, obj="columns")

    # Spot-check a few stable cells across the first 5 rows:
    # pick up to 3 columns (or all if fewer) and compare rows 0, 2, 4 (if available)
    cols_to_check = list(exp.columns[:3])
    rows_to_check = [i for i in [0, 2, 4] if i in exp.index]

    for r in rows_to_check:
        for c in cols_to_check:
            lv = first_5.loc[r, c]
            ev = exp.loc[r, c]
            assert (pd.isna(lv) and pd.isna(ev)) or (lv == ev), \
                f"Mismatch at row {r}, column '{c}': got {lv!r}, expected {ev!r}"
