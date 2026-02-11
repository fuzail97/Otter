from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q35"
points = 4

@test_case(points=2, hidden=True)
def test_q35_type(farmers_markets_locations_by_latitude):
    assert isinstance(farmers_markets_locations_by_latitude, Table)

@test_case(points=2, hidden=True)
def test_q35_sorted(farmers_markets_locations_by_latitude):
    latitudes = farmers_markets_locations_by_latitude.column("y")
    assert np.all(latitudes[:-1] >= latitudes[1:]), "Table is not sorted by latitude in descending order."
