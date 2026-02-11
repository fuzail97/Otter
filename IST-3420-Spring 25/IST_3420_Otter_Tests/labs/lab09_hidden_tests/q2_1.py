from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False
name = "q2_1"
points = 1.5

@test_case(points=1.5, hidden=True)
def test_q2_1(one_sample_mean, salaries):
    np.random.seed(42)
    v = one_sample_mean(salaries, 'salary', 100)
    assert isinstance(v, (int, float, np.floating)), "Return value must be numeric."
    np.random.seed(42)
    exp = np.mean(salaries.sample(100).column('salary'))
    assert np.isclose(v, exp, rtol=1e-08, atol=1e-08), "Incorrect sample mean."
