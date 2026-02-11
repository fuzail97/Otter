from otter.test_files import test_case
import numpy as np

OK_FORMAT = False
name = "q3_1"
points = 5


_DURATIONS = [2, 5]
_VAR_NAMES = [
    "two_minute_predicted_waiting_time",
    "five_minute_predicted_waiting_time"
]

@test_case(points=5, hidden=True)
def test_q3_1(two_minute_predicted_waiting_time, five_minute_predicted_waiting_time, slope, intercept):
    """predicted_waiting_time = slope * duration + intercept."""
    student_preds = [
        two_minute_predicted_waiting_time,
        five_minute_predicted_waiting_time
    ]
    for dur, var_name, pred in zip(_DURATIONS, _VAR_NAMES, student_preds):
        expected = slope * dur + intercept
        assert np.isclose(pred, expected, atol=1e-6), (
            f"{var_name} (for duration={dur}) is {pred:.6f}, "
            f"but should be {expected:.6f} (slope*{dur} + intercept)."
        )
