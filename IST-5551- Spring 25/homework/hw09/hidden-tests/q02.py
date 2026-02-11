from otter.test_files import test_case
import io
from contextlib import redirect_stdout

OK_FORMAT = False

name = "q02"
points = 1.25

@test_case(points=0.75, hidden=True)
def test_q02_triangle_basic(triangle1):
    f = io.StringIO()
    with redirect_stdout(f):
        triangle1("L", 3)
    result = f.getvalue().strip().split("\n")
    expected = ["L", "LL", "LLL"]
    assert result == expected, f"Expected {expected}, but got {result}"

@test_case(points=0.5, hidden=True)
def test_q02_triangle_custom(triangle1):
    f = io.StringIO()
    with redirect_stdout(f):
        triangle1("x", 4)
    result = f.getvalue().strip().split("\n")
    expected = ["x", "xx", "xxx", "xxxx"]
    assert result == expected, f"Expected {expected}, but got {result}"
