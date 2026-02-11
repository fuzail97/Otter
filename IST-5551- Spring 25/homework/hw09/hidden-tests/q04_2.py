from otter.test_files import test_case
import io
import sys
from contextlib import redirect_stdout

OK_FORMAT = False

name = "q04_2"
points = 2.5

@test_case(points=0.5, hidden=True)
def test_bottle_verse_structure(bottle_verse):
    """Test if bottle_verse prints 4 lines"""
    f = io.StringIO()
    with redirect_stdout(f):
        bottle_verse(99)
    output = f.getvalue().strip().split('\n')
    assert len(output) == 4, f"Expected 4 lines, got {len(output)}"

@test_case(points=0.5, hidden=True)
def test_bottle_verse_line1(bottle_verse):
    """Test if the first line is correct"""
    f = io.StringIO()
    with redirect_stdout(f):
        bottle_verse(99)
    lines = f.getvalue().strip().split('\n')
    expected = "99 bottles of beer on the wall"
    assert lines[0].strip() == expected, f"Expected '{expected}', got '{lines[0].strip()}'"

@test_case(points=0.5, hidden=True)
def test_bottle_verse_line2(bottle_verse):
    """Test if the second line is correct"""
    f = io.StringIO()
    with redirect_stdout(f):
        bottle_verse(99)
    lines = f.getvalue().strip().split('\n')
    expected = "99 bottles of beer"
    assert lines[1].strip() == expected, f"Expected '{expected}', got '{lines[1].strip()}'"

@test_case(points=0.5, hidden=True)
def test_bottle_verse_line3(bottle_verse):
    """Test if the third line is the fixed text"""
    f = io.StringIO()
    with redirect_stdout(f):
        bottle_verse(99)
    lines = f.getvalue().strip().split('\n')
    expected = "Take one down, pass it around"
    assert lines[2].strip() == expected, f"Expected '{expected}', got '{lines[2].strip()}'"

@test_case(points=0.5, hidden=True)
def test_bottle_verse_line4(bottle_verse):
    """Test if the final line uses n-1 bottles"""
    f = io.StringIO()
    with redirect_stdout(f):
        bottle_verse(99)
    lines = f.getvalue().strip().split('\n')
    expected = "98 bottles of beer on the wall"
    assert lines[3].strip() == expected, f"Expected '{expected}', got '{lines[3].strip()}'"
