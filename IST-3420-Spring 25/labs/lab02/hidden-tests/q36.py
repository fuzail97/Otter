from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q36"
points = 4

@test_case(points=2, hidden=True)
def test_q36_num_rows(berkeley_markets):
    assert berkeley_markets.num_rows == 3

@test_case(points=2, hidden=True)
def test_q36_city_values(berkeley_markets):
    assert list(berkeley_markets.column('city')) == ['Berkeley', 'Berkeley', 'Berkeley']
