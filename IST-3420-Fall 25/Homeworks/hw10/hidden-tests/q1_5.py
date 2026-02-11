from otter.test_files import test_case
import pandas as pd
import numpy as np

OK_FORMAT = False

name = "q1_5"
points = 20

@test_case(points=8, hidden=False)
def test_three_classify_basic(three_classify, test):
    """
    Test if `three_classify` accepts a row and returns a valid string label.
    """
    # Test on the first row of the test set
    test_row = test.iloc[0]
    result = three_classify(test_row)
    
    # Check return type
    assert isinstance(result, (str, np.str_)), f"Expected a string (e.g., 'Berkeley'), but got {type(result)}"
    
    # Check if the result is one of the known labels
    assert result in ['Berkeley', 'Stanford'], f"Prediction '{result}' is not a valid school name."

@test_case(points=12, hidden=True)
def test_accuracy_consistency(three_classify, test, accuracy):
    """
    Test if the calculated `accuracy` variable matches the actual performance 
    of the `three_classify` function on the provided `test` set.
    """
    # 1. Re-calculate accuracy using the student's own function
    correct_count = 0
    for i in range(len(test)):
        row = test.iloc[i]
        prediction = three_classify(row)
        if prediction == row['school']:
            correct_count += 1
            
    expected_accuracy = correct_count / len(test)
    
    # 2. Compare student's answer to the re-calculated one
    # We use np.isclose to avoid floating point rounding errors
    assert np.isclose(accuracy, expected_accuracy), \
        f"Your accuracy calculation seems off.\nBased on your three_classify function, accuracy should be {expected_accuracy}, but you submitted {accuracy}."