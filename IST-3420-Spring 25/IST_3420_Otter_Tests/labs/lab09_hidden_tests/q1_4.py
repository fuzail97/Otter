from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False
name = "q1_4"
points =1.5

@test_case(points=1.5, hidden=True)
def test_q1_4(height_mean, height_sd):
    assert np.isclose(height_mean, 64.049, rtol=5e-03, atol=0.05), "height_mean incorrect."
    assert np.isclose(height_sd, 2.525, rtol=5e-03, atol=0.05), "height_sd incorrect."
