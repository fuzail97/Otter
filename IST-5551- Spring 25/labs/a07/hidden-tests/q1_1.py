from otter.test_files import test_case
import re

OK_FORMAT = False

name = "q1_1"
points = 2

@test_case(points=2, hidden=True)
def test_q1_1_python_version(q1_1):
    assert re.match(r"Python 3\.\d+\.\d+", q1_1), f"Expected a Python 3 version, but got: {q1_1}"



# from otter.test_files import test_case
# import re

# OK_FORMAT = False

# name = "q1_1"
# points = 2

# @test_case(points=2, hidden=True)
# def test_q1_1(q1_1):
#     if isinstance(q1_1, list):
#         q1_1 = " ".join(q1_1).strip()
#     assert re.match(r"Python 3\.\d+\.\d+", q1_1), f"Expected a Python 3 version, but got: {q1_1}"
