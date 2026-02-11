from otter.test_files import test_case
import io
import sys
from contextlib import redirect_stdout

OK_FORMAT = False

name = "q04_1"
points = 1

@test_case(points=1, hidden=True)
def test_q04_1_bottle_line(bottle_line):
    """
    Checks whether bottle_line prints the correct format: 
    "42 bottles of beer on the wall"
    """
    captured_output = io.StringIO()
    sys.stdout = captured_output
    bottle_line(42, "on the wall")
    sys.stdout = sys.__stdout__

    output = captured_output.getvalue().strip()
    expected = "42 bottles of beer on the wall"
    assert output == expected, f"Expected '{expected}', got '{output}'"
