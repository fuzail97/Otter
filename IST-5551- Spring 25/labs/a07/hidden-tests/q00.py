from otter.test_files import test_case
import os

OK_FORMAT = False

name = "q00"
points = 2

@test_case(points=2, hidden=True)
def test_q00_workspace_python(q00):
    assert "workspace" in q00 and "python" in q00, f"Expected 'workspace' and 'python' in the working directory path, but got {q00}."


# from otter.test_files import test_case

# OK_FORMAT = False

# name = "q00"
# points = 2

# @test_case(points=2, hidden=True)
# def test_q00_workspace_python(q00):
#     if isinstance(q00, list):
#         q00 = " ".join(q00).strip()
#     assert "workspace" in q00 and "python" in q00, f"Expected 'workspace' and 'python' in the working directory path, but got {q00}."
