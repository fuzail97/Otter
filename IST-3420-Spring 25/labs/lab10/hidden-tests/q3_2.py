from otter.test_files import test_case
import numpy as np
from datascience import Table

OK_FORMAT = False
name = "q3_2"
points = 5

faithful = Table.read_table("faithful.csv")

@test_case(points=2, hidden=True)
def test_q3_2_structure(faithful_predictions, slope, intercept):
    assert isinstance(faithful_predictions, Table), (
        "faithful_predictions must be a Table."
    )
    n = faithful.num_rows
    assert faithful_predictions.num_rows == n, (
        f"faithful_predictions must have {n} rows."
    )
    assert faithful_predictions.num_columns >= 3, (
        "faithful_predictions must have at least three columns "
        "(duration, wait, predicted)."
    )


@test_case(points=3, hidden=True)
def test_q3_2_values(faithful_predictions, slope, intercept):
    orig_d = faithful.column("duration")
    orig_w = faithful.column("wait")
    # Verify original data preserved
    assert np.allclose(faithful_predictions.column(0), orig_d), (
        "Column 0 of faithful_predictions should be the original 'duration'."
    )
    assert np.allclose(faithful_predictions.column(1), orig_w), (
        "Column 1 of faithful_predictions should be the original 'wait'."
    )
    # Verify predicted waits
    student_preds = faithful_predictions.column(2)
    expected = slope * orig_d + intercept
    assert np.allclose(student_preds, expected, atol=1e-3), (
        "Predicted waits must equal slope*duration + intercept (within ±0.001)."
    )