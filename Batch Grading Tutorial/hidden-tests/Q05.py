from otter.test_files import test_case
import pandas as pd
import numpy as np

OK_FORMAT = False
name   = "Q05"
points = 3

@test_case(points=1, hidden=True)
def test_q05_types(h_pp, l_pp, avg_pp):
    for name, val in [("h_pp", h_pp), ("l_pp", l_pp), ("avg_pp", avg_pp)]:
        assert isinstance(val, (int, float, np.floating)), f"{name} must be numeric"

@test_case(points=2, hidden=True)
def test_q05_values(h_pp, l_pp, avg_pp, ecom):
    assert "Purchase Price" in ecom.columns, "'Purchase Price' column not found"
    s = ecom["Purchase Price"].astype(float)

    exp_max = float(s.max())
    exp_min = float(s.min())
    exp_avg = float(s.mean())

    atol = 1e-8  
    assert abs(h_pp - exp_max) <= atol, f"highest mismatch: expected {exp_max}, got {h_pp}"
    assert abs(l_pp - exp_min) <= atol, f"lowest mismatch: expected {exp_min}, got {l_pp}"
    assert abs(avg_pp - exp_avg) <= 1e-6, f"average mismatch: expected {exp_avg}, got {avg_pp}"
