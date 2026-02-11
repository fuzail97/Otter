

from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q35"
points = 4


@test_case(points=1, hidden=True)
def test_q35_columns(with_previous_compensation):
    """
    Check if the 'with_previous_compensation' table contains the expected columns.
    """
    expected_columns = [
        "Rank", "Name", "Company (Headquarters)", "Total Pay", "% Change", 
        "Cash Pay", "Equity Pay", "Other Pay", "Ratio of CEO pay to average industry worker pay", 
        "Total Pay ($)", "2014 Total Pay ($)"
    ]
    assert all(col in with_previous_compensation.labels for col in expected_columns), \
        f"Expected columns {expected_columns}, but got {with_previous_compensation.labels}."

@test_case(points=1, hidden=True)
def test_q35_percent_change(with_previous_compensation):
    """
    Check if the '% Change' column is correctly converted to a number.
    """
    percent_change_value = with_previous_compensation.column("% Change").item(0)  # First entry
    processed_value = float(percent_change_value.strip("%"))  # Remove '%' and convert to float
    expected_value = -3.0  

    assert processed_value == expected_value, \
        f"Expected {expected_value}, but got {processed_value}."


@test_case(points=1, hidden=True)
def test_q35_total_pay(with_previous_compensation):
    """
    Check if the 'Total Pay ($)' column contains expected values.
    """
    total_pay_value = with_previous_compensation.column("Total Pay ($)").item(0)  # First entry
    expected_value = 4.491e+07 
    assert np.isclose(total_pay_value, expected_value, atol=1e5), \
        f"Expected {expected_value}, but got {total_pay_value}."

@test_case(points=1, hidden=True)
def test_q35_2014_total_pay(with_previous_compensation):
    """
    Check if the '2014 Total Pay ($)' column contains expected values.
    """
    total_pay_2014_value = with_previous_compensation.column("2014 Total Pay ($)").item(0)  # First entry
    expected_value = 4.62982e+07 
    assert np.isclose(total_pay_2014_value, expected_value, atol=1e5), \
        f"Expected {expected_value}, but got {total_pay_2014_value}."