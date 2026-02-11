from otter.test_files import test_case
import numpy as np
import pandas as pd

OK_FORMAT = False
name  = "q2_7"
points = 5

# Create a small dummy dataframe to use during testing
# This ensures the test works even if the real 'fifa' dataframe isn't loaded
mock_fifa = pd.DataFrame({
    'age': np.array([20, 30]),
    'value_eur': np.array([1000, 2000])
})

def run_rmse_with_mock(rmse_func, slope, intercept):
    """
    Helper to inject mock_fifa into the student's function scope
    temporarily, run it, and return the result.
    """
    # 1. Check if 'fifa' exists in the function's globals; save it if so
    func_globals = rmse_func.__globals__
    original_fifa = func_globals.get('fifa', None)
    has_original = 'fifa' in func_globals

    # 2. Inject our mock dataframe
    func_globals['fifa'] = mock_fifa

    try:
        # 3. Run the function
        return float(rmse_func(slope, intercept))
    finally:
        # 4. Clean up: Restore original 'fifa' or remove the mock
        if has_original:
            func_globals['fifa'] = original_fifa
        else:
            del func_globals['fifa']

# ---- 2 pts: visible basic check ----
@test_case(points=2, hidden=False)
def test_q2_7_visible(rmse):
    """
    rmse(0, 0) with mock data should return a finite, non-negative number.
    """
    val = run_rmse_with_mock(rmse, 0, 0)
    assert np.isfinite(val) and val >= 0

# ---- 3 pts: hidden robustness check ----
@test_case(points=3, hidden=True)
def test_q2_7_hidden(rmse):
    """
    Check correctness on known mock data.
    Mock Data: Age=[20, 30], Value=[1000, 2000]
    
    Test Case 1: Slope=100, Intercept=-1000
      Preds: 20*100-1000=1000, 30*100-1000=2000
      Errors: 0, 0  -> RMSE should be 0.0
      
    Test Case 2: Slope=0, Intercept=0
      Preds: 0, 0
      Errors: -1000, -2000 
      SqErrors: 1,000,000, 4,000,000 -> Mean: 2,500,000
      RMSE: sqrt(2,500,000) ≈ 1581.1388
    """
    # Test Exact Match (RMSE = 0)
    res_zero = run_rmse_with_mock(rmse, 100, -1000)
    assert np.isclose(res_zero, 0.0, atol=1e-5), f"Expected RMSE of 0 for perfect prediction, got {res_zero}"

    # Test Bad Fit
    res_bad = run_rmse_with_mock(rmse, 0, 0)
    expected_bad = np.sqrt(2500000)
    assert np.isclose(res_bad, expected_bad, rtol=1e-5), f"Expected RMSE approx {expected_bad}, got {res_bad}"