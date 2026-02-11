from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q41"
points = 4


@test_case(points=1, hidden=True)
def test_q41_type(year_population_crossed_6_billion):
    """
    Test if `year_population_crossed_6_billion` is an integer or np.int64.
    """
    assert isinstance(year_population_crossed_6_billion, (int, np.int64)), \
        f"Expected type int or np.int64 but got {type(year_population_crossed_6_billion)}"

@test_case(points=3, hidden=True)
def test_q41_population_table_computation(population, year_population_crossed_6_billion):
    """
    Dynamically compute and validate the year when the population first crossed 6 billion.
    """
    filtered_population = population.where('Population', are.above(6_000_000_000))
    expected_year = filtered_population.column('Year').item(0)
    
    assert year_population_crossed_6_billion == expected_year, \
        f"Expected year {expected_year} but got {year_population_crossed_6_billion}"
