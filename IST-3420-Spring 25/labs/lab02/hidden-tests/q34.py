from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q34"
points = 4

@test_case(points=2, hidden=True)
def test_q34_columns(farmers_markets_without_fmid):
    assert farmers_markets_without_fmid.num_columns == 57

@test_case(points=2, hidden=True)
def test_q34_removed_columns(farmers_markets_without_fmid):
    assert "FMID" not in farmers_markets_without_fmid.labels
    assert "updateTime" not in farmers_markets_without_fmid.labels

