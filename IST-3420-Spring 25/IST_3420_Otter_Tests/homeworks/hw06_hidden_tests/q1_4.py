from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_4"
points = 4

@test_case(points=1, hidden=True)
def test_q1_4_type(net_gain_red):
    """
    Check that net_gain_red returns an integer or numpy integer.
    """
    result = net_gain_red(100)
    assert isinstance(result, (int, np.integer)), (
        f"Expected int or numpy integer, but got {type(result)}."
    )

# @test_case(points=2, hidden=True)
# def test_q1_4_output(net_gain_red, wheel):
#     """
#     Dynamically computes the expected net gain and checks it against the function output.
#     """
#     num_bets = 1000
#     # Dynamically calculate expected gain
#     num_bets_table = wheel.sample(num_bets, with_replacement=True)
#     expected_gain = sum(num_bets_table.column("Winnings: Red"))
#     actual_gain = net_gain_red(num_bets)
#     assert np.isclose(actual_gain, expected_gain), (
#         f"Expected gain {expected_gain} for {num_bets} bets, but got {actual_gain}."
    # )

@test_case(points=3, hidden=True)
def test_q1_4_randomness(net_gain_red):
    """
    Checks that the function produces variable outputs on multiple calls,
    confirming the use of randomness.
    """
    results = [net_gain_red(1000) for _ in range(10)]
    unique_results = len(set(results))
    assert unique_results > 1, (
        "Expected variability in net gain from multiple calls, but got the same result each time. "
        "This suggests the function may not be sampling with replacement or lacks randomness."
    )
