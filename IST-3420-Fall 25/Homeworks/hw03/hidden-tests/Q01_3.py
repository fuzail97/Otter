from otter.test_files import test_case
import numpy as np
from datascience import *
import math          # style consistency

OK_FORMAT = False
name   = "Q01_3"
points = 5

DICT_MONEY = {
    "Garrett":  1_900,
    "Jase":    20_000,
    "Quincy":  23_000,
    "Canaan":  21_000,
    "Rhea":    19_000,
}

@test_case(points=5, hidden=True)
def test_q1_3_value(total_money):
    """
    total_money must be either…
    • the sum of *all* five values (84,900)  OR
    • the sum of Canaan and Rhea only (40,000)
    """
    full_sum     = sum(DICT_MONEY.values())               # 84,900
    partial_sum  = DICT_MONEY["Canaan"] + DICT_MONEY["Rhea"]   # 40,000

    assert total_money == full_sum or total_money == partial_sum, \
        f"Expected {full_sum} or {partial_sum}, got {total_money}."
