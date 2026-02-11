from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q21"
points = 4

@test_case(points=4, hidden=True)
def test_q21_value(total_pay_type):
    """
    Test if total_pay_type is of type str.
    """
    assert isinstance(total_pay_type, type), "total_pay_type should be a type object, not a value."
    assert isinstance(total_pay_type, type), "total_pay_type should be a type object, not a value."
    assert total_pay_type in (str, np.str_), f"Expected total_pay_type to be str or numpy.str_, but got {total_pay_type}"
 

 #total_pay_type = type(raw_compensation.column("Total Pay")[0]) shows output as numpy.str_


