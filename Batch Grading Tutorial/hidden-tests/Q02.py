from otter.test_files import test_case
import pandas as pd
import re

OK_FORMAT = False
name   = "Q02"
points = 3

@test_case(points=1, hidden=True)
def test_q02_presence(info, ecom):
    assert isinstance(ecom, pd.DataFrame), "ecom must be a DataFrame"
    assert (info is None) or isinstance(info, tuple) or isinstance(info, str), \
        "info must be None, a (rows, cols) tuple, or a captured info string"

@test_case(points=2, hidden=True)
def test_q02_correctness(info, ecom):
    rows, cols = ecom.shape

    # A) tuple (rows, cols)
    if isinstance(info, tuple):
        assert len(info) == 2 and all(isinstance(x, int) for x in info), \
            "tuple must be (rows, cols)"
        assert info == (rows, cols), f"Expected {(rows, cols)}, got {info}"
        return

    # B) captured info string: check expected lines and counts
    if isinstance(info, str):
        text = info
        m_rows = re.search(r"RangeIndex:\s*(\d+)\s*entries", text)
        m_cols = re.search(r"Data columns \(total\s*(\d+)\s*columns\):", text)
        assert m_rows and m_cols, "info string missing row/column lines"
        assert int(m_rows.group(1)) == rows, "Row count in info string does not match ecom.shape"
        assert int(m_cols.group(1)) == cols, "Column count in info string does not match ecom.shape"
        return

    # C) None from ecom.info(): accept as valid usage
    assert info is None, "info should be None only if ecom.info() was called"
