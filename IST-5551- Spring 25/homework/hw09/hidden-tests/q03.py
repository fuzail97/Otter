from otter.test_files import test_case
import io
from contextlib import redirect_stdout

OK_FORMAT = False

name = "q03"
points = 1.25



@test_case(points=0.5, hidden=True)
def test_q03_rectangle1_basic(rectangle1):
    f = io.StringIO()
    with redirect_stdout(f):
        rectangle1("H", 5, 4)
    result = f.getvalue().strip().split("\n")
    expected = ["HHHHH", "HHHHH", "HHHHH", "HHHHH"]
    assert result == expected, f"Expected {expected}, but got {result}"

@test_case(points=0.75, hidden=True)
def test_q03_rectangle1_different_size(rectangle1):
    f = io.StringIO()
    with redirect_stdout(f):
        rectangle1("*", 3, 2)
    result = f.getvalue().strip().split("\n")
    expected = ["***", "***"]
    assert result == expected, f"Expected {expected}, but got {result}"



# @test_case(points=1, hidden=True)
# def test_q03_rectangle_basic():
#     from __main__ import rectangle as text_rectangle  # explicitly get student's function. we are doing this as otter is mistakenly importing or referencing a 2-parameter function (likely the turtle graphics one from q05).
#     f = io.StringIO()
#     with redirect_stdout(f):
#         text_rectangle("H", 5, 4)
#     result = f.getvalue().strip().split("\n")
#     expected = ["HHHHH", "HHHHH", "HHHHH", "HHHHH"]
#     assert result == expected, f"Expected {expected}, but got {result}"

# @test_case(points=1, hidden=True)
# def test_q03_rectangle_different_size():
#     from __main__ import rectangle as text_rectangle  # again, refer to student's function
#     f = io.StringIO()
#     with redirect_stdout(f):
#         text_rectangle("*", 3, 2)
#     result = f.getvalue().strip().split("\n")
#     expected = ["***", "***"]
#     assert result == expected, f"Expected {expected}, but got {result}"
