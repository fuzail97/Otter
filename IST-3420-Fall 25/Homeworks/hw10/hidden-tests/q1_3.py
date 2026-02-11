from otter.test_files import test_case
import numpy as np

OK_FORMAT = False

name = "q1_3"
points = 15

@test_case(points=6, hidden=False)
def test_features_basic(features):
    """
    Test if `features` is an array of strings.
    """
    # Check if it is an array or list
    assert isinstance(features, (np.ndarray, list)), "features should be a numpy array or a list"
    
    # Check if the length is correct (should be 2: latitude and longitude)
    assert len(features) == 2, f"Expected 2 features, but found {len(features)}"
    
    # Check if the elements are strings
    assert isinstance(features[0], str), "The elements in the array must be strings"

@test_case(points=9, hidden=True)
def test_features_content(features):
    """
    Test if `features` contains the correct column names.
    """
    # Convert to list for easier checking
    f_list = list(features)
    
    # Check for the correct columns
    assert 'latitude' in f_list, "Missing feature: 'latitude'"
    assert 'longitude' in f_list, "Missing feature: 'longitude'"
    
   