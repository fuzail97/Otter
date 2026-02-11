from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q212"
points = 4

@test_case(points=1, hidden=True)
def test_hello_world_components_type(hello_world_components):
    """
    Test if `hello_world_components` is a numpy array.
    """
    assert isinstance(hello_world_components, np.ndarray), f"Expected type numpy.ndarray, but got {type(hello_world_components)}"

@test_case(points=1, hidden=True)
def test_hello_world_components_length(hello_world_components):
    """
    Test if `hello_world_components` contains exactly 5 elements.
    """
    assert len(hello_world_components) == 5, f"Expected array length of 5, but got {len(hello_world_components)}"

@test_case(points=2, hidden=True)
def test_q212_hello_world_components(hello_world_components):
    """
    Test if hello_world_components matches the expected arrays.
    """
    expected_values_1 = ['Hello', ',', ' ', 'world', '!']
    expected_values_2 = ["Hello'", ",", " ", "world", "!"]

    # Check if the elements match either version
    assert (
        all(hello_world_components == np.array(expected_values_1)) or
        all(hello_world_components == np.array(expected_values_2))
    ), f"Expected array {expected_values_1} or {expected_values_2}, but got {hello_world_components}"
