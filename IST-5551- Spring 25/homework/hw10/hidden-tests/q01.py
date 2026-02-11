from otter.test_files import test_case

OK_FORMAT = False
name = "q_xor_logic"
points = 1

@test_case(points=1)
def test_xor_result_value(result):
    """Checks if the result contains the correct XOR output of a = True, b = False"""
    try:
        assert result is True, f"Expected result to be True, got {result}"
    except NameError:
        raise AssertionError("Variable 'result' is not defined.")
