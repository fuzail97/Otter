
from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q2_3"
points = 4


@test_case(points=1, hidden=True)
def test_q2_3_columns(department_ranges):
    """
    Check if department_ranges has the correct columns.
    """
    expected_columns = {"Department", "Community Health", "Culture & Recreation", 
                        "General Administration & Finance", "Human Welfare & Neighborhood Development", 
                        "Public Protection", "Public Works, Transportation & Commerce"}
    assert set(department_ranges.labels) == expected_columns, \
        f"Expected columns {expected_columns}, but got {set(department_ranges.labels)}"

@test_case(points=1, hidden=True)
def test_q2_3_num_rows(department_ranges):
    """
    Check if department_ranges has the correct number of rows.
    """
    expected_rows = 51  
    assert department_ranges.num_rows == expected_rows, \
        f"Expected {expected_rows} rows, but got {department_ranges.num_rows}"

@test_case(points=2, hidden=True)
def test_q2_3_values(department_ranges):
    """
    Check if specific values exist in the table.
    """
    department = "Art Commission"
    expected_value = 251823  
    actual_value = department_ranges.where("Department", department).column("Culture & Recreation").item(0)

    assert actual_value == expected_value, \
        f"Expected {expected_value} for {department}, but got {actual_value}"

