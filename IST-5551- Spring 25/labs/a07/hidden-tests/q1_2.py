from otter.test_files import test_case

OK_FORMAT = False

name = "q1_2"
points = 2

@test_case(points=2, hidden=True)
def test_q1_2_hello_world(q1_2):
    valid_outputs = {
        "Hello World",
        "Hello, World",
        "hello world",
        "hello, world",
        "helloworld",
        "hello,world",
        "hello, world\nhello, world from VS Code"
    }
    assert q1_2.strip() in valid_outputs, f"Expected a valid 'Hello World' output, but got: {q1_2}"



# from otter.test_files import test_case

# OK_FORMAT = False

# name = "q1_2"
# points = 2

# valid_outputs = {
#         "Hello World",
#         "Hello, World",
#         "hello world",
#         "hello, world",
#         "helloworld",
#         "hello,world",
#         "hello, world\nhello, world from VS Code"
#     }

# @test_case(points=2, hidden=True)
# def test_q1_2(q1_2):
#     if isinstance(q1_2, list):
#         q1_2 = " ".join(q1_2).strip()
#     assert q1_2.strip() in valid_outputs, f"Expected a valid 'Hello World' output, but got: {q1_2}"

