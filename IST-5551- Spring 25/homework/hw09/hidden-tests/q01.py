from otter.test_files import test_case
import io
from contextlib import redirect_stdout

OK_FORMAT = False

name = "q01"
points = 1.25

@test_case(points=0.5, hidden=True)
def test_q01_monty(print_right):
    f = io.StringIO()
    with redirect_stdout(f):
        print_right("Monty")
    result = f.getvalue().rstrip("\n")  # remove trailing newline
    expected = " " * 35 + "Monty"
    assert result == expected, f"Expected: '{expected}', but got: '{result}'"

@test_case(points=0.75, hidden=True)
def test_q01_flying(print_right):
    f = io.StringIO()
    with redirect_stdout(f):
        print_right("Flying Circus")
    result = f.getvalue().rstrip("\n")
    expected = " " * 27 + "Flying Circus"
    assert result == expected, f"Expected: '{expected}', but got: '{result}'"
