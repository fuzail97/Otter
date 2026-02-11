from otter.test_files import test_case
import numpy as np

OK_FORMAT = False
name = "q5_3"
points = 5

# —— Change these to test other durations —— #
_DURATIONS = [2, 5]
# —————————————————————————————————————— #

@test_case(points=5, hidden=True)
def test_q5_3(predict_wait, wait_below_3, wait_above_3):
    """
    Q5.3: predict_wait should delegate to wait_below_3 for duration < 3,
    and wait_above_3 for duration >= 3.
    """
    for d in _DURATIONS:
        # Compute what branch should return
        expected = wait_below_3(d) if d < 3 else wait_above_3(d)
        actual = predict_wait(d)
        assert isinstance(actual, (int, float, np.floating)), (
            f"predict_wait({d}) returned a non-number: {actual!r}"
        )
        assert np.isclose(actual, expected, atol=1e-6), (
            f"predict_wait({d}) = {actual:.6f}, but expected {expected:.6f} "
            f"(got from {'wait_below_3' if d<3 else 'wait_above_3'})."
        )
