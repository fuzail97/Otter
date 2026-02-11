from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q4_3"
points = 5 

@test_case(points=5, hidden=True)
def test_relative_change_values(gws_relative_change, linguistics_relative_change, rhetoric_relative_change):
    """
    Test that the relative changes are correct based on dynamic calculations.
    """
    gws_expected = (abs(28 - 17) / 17) * 100
    linguistics_expected = (abs(67 - 49) / 49) * 100
    rhetoric_expected = (abs(56 - 113) / 113) * 100

    assert abs(gws_relative_change - gws_expected) < 0.01, f"Expected `gws_relative_change` to be {gws_expected}, but got {gws_relative_change}"
    assert abs(linguistics_relative_change - linguistics_expected) < 0.01, f"Expected `linguistics_relative_change` to be {linguistics_expected}, but got {linguistics_relative_change}"
    assert abs(rhetoric_relative_change - rhetoric_expected) < 0.01, f"Expected `rhetoric_relative_change` to be {rhetoric_expected}, but got {rhetoric_relative_change}"
