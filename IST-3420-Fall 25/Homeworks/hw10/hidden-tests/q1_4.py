from otter.test_files import test_case
import pandas as pd
import numpy as np

OK_FORMAT = False

name = "q1_4"
points = 20

@test_case(points=6, hidden=False)
def test_classify_basic(classify, train, test):
    """
    Test if `classify` returns a string (the label).
    """
    # Pick the first row from the actual test set to ensure format compatibility
    test_row = test.iloc[0]
    
    # Run with k=1
    result = classify(test_row, 1, train)
    
    # Check if the result is a string (e.g., 'Berkeley' or 'Stanford')
    is_string = isinstance(result, (str, np.str_))
    assert is_string, f"Expected classify to return a string, but got {type(result)}"

@test_case(points=14, hidden=True)
def test_classify_accuracy(classify):
    """
    Test logic with a simple, manually created dataset.
    We use 'latitude' and 'longitude' because the function likely uses the global 'features' variable.
    """
    # 1. Create a tiny Dummy Training Set
    # Point A is at (0,0), Point B is at (10,10)
    dummy_train = pd.DataFrame({
        'latitude': [0, 0, 10, 10],
        'longitude': [0, 0, 10, 10],
        'school': ['SchoolA', 'SchoolA', 'SchoolB', 'SchoolB']
    })
    
    # 2. Create a Dummy Test Row close to SchoolA
    # Point (1, 1) is much closer to (0,0) than (10,10)
    dummy_test_row = pd.Series({'latitude': 1, 'longitude': 1})
    
    # 3. Classify with k=3
    # It should easily pick 'SchoolA'
    prediction = classify(dummy_test_row, 3, dummy_train)
    
    assert prediction == 'SchoolA', \
        f"Logic check failed. Point (1,1) should be classified as 'SchoolA' (neighbors are at 0,0), but got '{prediction}'"