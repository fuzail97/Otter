from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_1"
points = 4

from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q1_1"
points = 4

@test_case(points=2, hidden=True)
def test_q1_1_structure(burritos):
    """
    Check if 'burritos' has the correct structure: column labels and number of rows.
    """
    expected_labels = {"Name", "Menu_Item", "Yelp", "Google", "Overall", "Cost"}
    assert set(burritos.labels) == expected_labels, \
        f"Expected columns {expected_labels}, but got {set(burritos.labels)}."
    
    expected_num_rows = 212  
    assert burritos.num_rows == expected_num_rows, \
        f"Expected {expected_num_rows} rows, but got {burritos.num_rows}."

@test_case(points=2, hidden=True)
def test_q1_1_single_value(burritos):
    """
    Check if a specific row in the 'burritos' table has the expected value.
    """
    name = "Burros and Fries"
    menu_item = "Shrimp California"
    expected_value = 6.99  

    actual_value = burritos.where("Name", name).where("Menu_Item", menu_item).column("Cost").item(0)

    assert np.isclose(actual_value, expected_value, atol=1e-2), \
        f"Expected cost {expected_value}, but got {actual_value}."



