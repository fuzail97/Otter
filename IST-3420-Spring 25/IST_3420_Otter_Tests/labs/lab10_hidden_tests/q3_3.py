from otter.test_files import test_case
import numpy as np
from datascience import Table

OK_FORMAT = False
name = "q3_3"
points = 5

faithful = Table.read_table("faithful.csv")

@test_case(points=2, hidden=True)
def test_q3_3_structure(faithful_residuals, faithful_predictions):
    n = faithful.num_rows
    assert faithful_residuals.num_rows == n, (
        f"faithful_residuals should have {n} rows."
    )
    assert faithful_predictions.num_rows == n, (
        f"faithful_predictions should have {n} rows."
    )
    assert "residual" in faithful_residuals.labels, (
        "faithful_residuals must have a column named 'residual'."
    )


@test_case(points=3, hidden=True)
def test_q3_3_values(faithful_residuals, faithful_predictions):
    actual = faithful.column("wait")
    predicted = faithful_predictions.column(2)
    expected = actual - predicted
    student = faithful_residuals.column("residual")
    assert np.allclose(student, expected, atol=1e-6), (
        "Values in 'residual' must equal wait minus predicted wait (within 1e-6)."
    )
