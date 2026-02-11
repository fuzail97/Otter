from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q4_4"
points = 4 

@test_case(points=4, hidden=True)
def test_biggest_rel_change_value(gws_relative_change, linguistics_relative_change, rhetoric_relative_change, biggest_rel_change_major):
    """
    Test if the selected major corresponds to the biggest relative change.
    """
    changes = [gws_relative_change, linguistics_relative_change, rhetoric_relative_change]
    expected_major = changes.index(max(changes)) + 1  # Adding 1 since the list is 0-indexed, but answers are 1-indexed
    assert biggest_rel_change_major == expected_major, (
        f"Expected the biggest relative change major to be {expected_major}, but got {biggest_rel_change_major}"
    )

