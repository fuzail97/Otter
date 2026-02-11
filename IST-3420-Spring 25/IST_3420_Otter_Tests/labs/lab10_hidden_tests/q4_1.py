from otter.test_files import test_case
import numpy as np

OK_FORMAT = False
name = "q4_1"
points = 5

_DURATIONS = [0, 2.5, 60]
_VAR_NAMES = [
    "zero_minute_predicted_waiting_time",
    "two_point_five_minute_predicted_waiting_time",
    "hour_predicted_waiting_time"
]

@test_case(points=5, hidden=True)
def test_q4_1_values(
    zero_minute_predicted_waiting_time,
    two_point_five_minute_predicted_waiting_time,
    hour_predicted_waiting_time,
    slope,
    intercept
):
    student_preds = [
        zero_minute_predicted_waiting_time,
        two_point_five_minute_predicted_waiting_time,
        hour_predicted_waiting_time
    ]
    for dur, name, pred in zip(_DURATIONS, _VAR_NAMES, student_preds):
        expected = slope * dur + intercept
        assert np.isclose(pred, expected, atol=1e-3), (
            f"{name} (for duration={dur}) is {pred:.3f}, but should be "
            f"{expected:.3f} (slope*{dur} + intercept within ±0.001)."
        )