from otter.test_files import test_case
import pandas as pd

OK_FORMAT = False
name   = "Q03"
points = 3

# Expected dtype strings by column (in exact order)
EXPECTED_DTYPES = pd.Series(
    {
        "Address": "object",
        "Lot": "object",
        "AM or PM": "object",
        "Browser Info": "object",
        "Company": "object",
        "Credit Card": "int64",
        "CC Exp Date": "object",
        "CC Security Code": "int64",
        "CC Provider": "object",
        "Email": "object",
        "Job": "object",
        "IP Address": "object",
        "Language": "object",
        "Purchase Price": "float64",
    },
    name="dtype",
    dtype="object",
)

@test_case(points=1.5, hidden=True)
def test_q03_df_dtypes(df_dtypes, ecom):
    # Require a Series equal to ecom.dtypes, but compare as strings for clarity
    assert isinstance(df_dtypes, pd.Series), "df_dtypes must be a pandas Series (use ecom.dtypes)"
    got = df_dtypes.astype(str)
    # Exact same column order and names
    assert list(got.index) == list(EXPECTED_DTYPES.index), \
        "Column names or order do not match expected"
    # Exact same dtype strings
    assert (got.values == EXPECTED_DTYPES.values).all(), \
        "One or more dtypes do not match the expected values"

@test_case(points=1.5, hidden=True)
def test_q03_cc_dtype(cc_dtype, ecom):
    # Must match the dtype of the 'Credit Card' column
    assert "Credit Card" in ecom.columns, "'Credit Card' column not found"
    expected = str(ecom["Credit Card"].dtype)
    got = str(cc_dtype)
    assert got == expected, f"'Credit Card' dtype mismatch: expected {expected}, got {got}"
