from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q33"
points = 4

@test_case(points=2, hidden=True)
def test_q33_columns(farmers_markets_locations):
    expected_columns = ["MarketName", "State", "city", "x", "y"]
    assert hasattr(farmers_markets_locations, "labels"), "Variable 'farmers_markets_locations' is not a valid table."
    assert sorted(farmers_markets_locations.labels) == sorted(expected_columns), \
        f"Expected columns {expected_columns}, but got {sorted(farmers_markets_locations.labels)}."

@test_case(points=2, hidden=True)
def test_q33_rows(farmers_markets_locations):
    expected_rows = 8546
    assert hasattr(farmers_markets_locations, "num_rows"), "Variable 'farmers_markets_locations' is not a valid table."
    assert farmers_markets_locations.num_rows == expected_rows, \
        f"Expected {expected_rows} rows, but got {farmers_markets_locations.num_rows}."

