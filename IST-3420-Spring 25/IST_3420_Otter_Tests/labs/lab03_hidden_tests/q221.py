from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q221"
points = 4

@test_case(points=4, hidden=True)
def test_q221_population_1973(population_1973, population_amounts):
    """
    Test if `population_1973` correctly uses `population_amounts.item(23)` for the world population in 1973.
    """
    expected_population_1973 = population_amounts.item(23)
    
    assert population_1973 == expected_population_1973, \
        f"Expected population for 1973 to be {expected_population_1973}, but got {population_1973}"
