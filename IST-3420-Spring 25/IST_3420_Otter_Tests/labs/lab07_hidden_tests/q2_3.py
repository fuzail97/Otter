from otter.test_files import test_case
import numpy as np

OK_FORMAT = False
name = "q2_3"
points = 1.5

@test_case(points=0.5, hidden=True)
def test_q2_3_labels(means):
    expected_labels = ["won", "star baker awards mean"]
    assert list(means.labels) == expected_labels, f"Expected labels {expected_labels}, but got {list(means.labels)}"

@test_case(points=1, hidden=True)
def test_q2_3_values(means):
    expected = [(0, 0.6517857142857143), (1, 1.5)]
    actual = [(means.column("won").item(i), means.column("star baker awards mean").item(i)) for i in range(means.num_rows)]
    
    for (exp_won, exp_val), (act_won, act_val) in zip(expected, actual):
        assert exp_won == act_won, f"Expected group label {exp_won}, but got {act_won}"
        assert np.isclose(exp_val, act_val, atol=1e-3), f"Expected mean {exp_val}, but got {act_val}"
