from otter.test_files import test_case
import numpy as np
from datascience import *


OK_FORMAT = False

name = "q1_7"
points = 4

@test_case(points=1, hidden=True)
def test_q1_7_len(model_proportions):
    """
    q1_7 - 1 result:
    Trying: len(model_proportions) % 2 == 0
    Expecting: True
    """
    assert hasattr(model_proportions, "__len__"), (
        "model_proportions must be something with a length, got an object with no __len__."
    )
    assert len(model_proportions) % 2 == 0, (
        f"Expected len(model_proportions) to be an even number, got {len(model_proportions)}."
    )

@test_case(points=1, hidden=True)
def test_q1_7_sum(model_proportions):
    """
    q1_7 - 3 result:
    Trying: sum(model_proportions) == 1
    Expecting: True
    """
    # Must be iterable
    assert hasattr(model_proportions, "__iter__"), (
        "model_proportions must be iterable, got an object that can't be summed."
    )
    total = sum(model_proportions)
    assert np.isclose(total, 1, atol=1e-8), (
        f"Expected sum(model_proportions) to be ~1, got {total}."
    )



@test_case(points=1, hidden=True)
def test_q1_7_prop_val(simulation_proportion_correct):
    """
    q1_7 - 5 result:
    Trying: round(simulation_proportion_correct, 2)
    Expecting: 0.49
    """
    rounded_val = round(simulation_proportion_correct, 2)
    expected = 0.49
    assert np.isclose(rounded_val, expected, atol=1e-8), (
        f"Expected round(simulation_proportion_correct, 2) = {expected}, got {rounded_val}."
    )

@test_case(points=1, hidden=True)
def test_q1_7_one_stat(one_statistic):
    """
    q1_7 - 6 result:
    Trying: round(one_statistic, 2) - 0.95 < 0.05
    Expecting: True
    """
    # We replicate the original condition: round(one_statistic, 2) - 0.95 < 0.05
    val = round(one_statistic, 2)
    diff = val - 0.95
    assert diff < 0.05, (
        f"Expected round(one_statistic, 2) to be within 0.05 of 0.95, got difference of {diff}."
    )