from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False
name = "q1_3"
points = 1.5

@test_case(points=1.5, hidden=True)
def test_q1_3(age_mean, age_sd):
    assert np.isclose(age_mean, 27.228, rtol=1e-03, atol=1e-03), "age_mean incorrect."
    assert np.isclose(age_sd, 5.815, rtol=1e-03, atol=1e-03), "age_sd incorrect."
