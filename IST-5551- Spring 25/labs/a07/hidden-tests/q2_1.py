
from otter.test_files import test_case

OK_FORMAT = False

name = "q2_1"
points = 2

@test_case(points=1, hidden=True)
def test_q2_1_variations(q2_1):
    valid_outputs = [
        "Hello World",
        "Hello, World",
        "hello world",
        "hello, world",
        "helloworld",
        "hello,world"
    ]
    assert any(output in q2_1 for output in valid_outputs), f"Output should contain one of {valid_outputs}, but got: {q2_1}"

@test_case(points=1, hidden=True)
def test_q2_1_vs_code(q2_1):
    assert "hello, world from VS Code" in q2_1, "Expected output 'hello, world from VS Code' not found."



# from otter.test_files import test_case

# OK_FORMAT = False

# name = "q2_1"
# points = 2

# valid_outputs = {
#     "Hello World",
#     "Hello, World",
#     "hello world",
#     "hello, world",
#     "helloworld",
#     "hello,world"
# }

# @test_case(points=1, hidden=True)
# def test_q2_1_1(q2_1):
#     if isinstance(q2_1, list):
#         q2_1 = " ".join(q2_1).strip()
#     assert any(output in q2_1 for output in valid_outputs), f"Output should contain one of {valid_outputs}, but got: {q2_1}"

# @test_case(points=1, hidden=True)
# def test_q2_1_2(q2_1):
#     if isinstance(q2_1, list):
#         q2_1 = " ".join(q2_1).strip()
#     assert "hello, world from VS Code" in q2_1, "Expected output 'hello, world from VS Code' not found."
