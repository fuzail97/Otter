from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_4"
points = 4

@test_case(points=4, hidden=True)
def test_q1_4_random_values(california_burritos):
    """
    Check if some random values in the table are correct without relying on fixed column names.
    """

    # Finding column names dynamically
    column_names = california_burritos.labels  
    menu_col = column_names[0]  
    avg_col = column_names[1]   

    # Test known values using dynamically found column names
    expected_value_1 = 4.36667  
    actual_value_1 = california_burritos.where(menu_col, "California Chipotle").column(avg_col).item(0)
    assert np.isclose(actual_value_1, expected_value_1, atol=1e-5), \
        f"Expected {expected_value_1}, but got {actual_value_1}"

    expected_value_2 = 3.5242  
    actual_value_2 = california_burritos.where(menu_col, "California").column(avg_col).item(0)
    assert np.isclose(actual_value_2, expected_value_2, atol=1e-5), \
        f"Expected {expected_value_2}, but got {actual_value_2}"

# @test_case(points=4, hidden=True)
# def test_q1_4_random_values(california_burritos):
#     """
#     Check if some random values in 'Overall average' are correct.
#     """
    
#     expected_value_1 = 4.36667  
#     actual_value_1 = california_burritos.where("Menu_Item", "California Chipotle").column("Overall average").item(0)
#     assert np.isclose(actual_value_1, expected_value_1, atol=1e-5), \
#         f"Expected {expected_value_1}, but got {actual_value_1}"

#     expected_value_2 = 3.5242  
#     actual_value_2 = california_burritos.where("Menu_Item", "California").column("Overall average").item(0)
#     assert np.isclose(actual_value_2, expected_value_2, atol=1e-5), \
#         f"Expected {expected_value_2}, but got {actual_value_2}"

