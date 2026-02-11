from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q36"
points = 4

@test_case(points=4, hidden=True)
def test_q36_value(average_pay_2014):
    """
    Check if average_pay_2014 is correctly computed.
    """
    expected_value = 11794790.817048479
    assert np.isclose(average_pay_2014, expected_value, atol=0.0001) , \
        f"Expected {expected_value}, but got {average_pay_2014}"
