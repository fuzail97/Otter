from otter.test_files import test_case
import pandas as pd
import numpy as np

OK_FORMAT = False

name = "q1_2"
points = 20

@test_case(points=6, hidden=False)
def test_train_test_dimensions(train, test):
    """
    Test that `train` and `test` are DataFrames with the correct row counts.
    """
    #Checking basic types
    assert isinstance(train, pd.DataFrame), "Expected `train` to be a pandas DataFrame"
    assert isinstance(test, pd.DataFrame), "Expected `test` to be a pandas DataFrame"
    
    assert len(train) == 75, f"Expected `train` to have exactly 75 rows, but got {len(train)}"
    assert len(test) == 25, f"Expected `test` to have exactly 25 rows, but got {len(test)}"

@test_case(points=14, hidden=True)
def test_split_validity(train, test, coordinates):
    """
    Universal test case for split validity.
    Handles mismatches between datascience.Table and pandas.DataFrame,
    and accounts for students resetting the index or mocking attributes.
    """
    import pandas as pd
    import numpy as np

    # --- HELPER: Normalize Data ---
    def get_info(obj):
        # Case A: datascience.Table
        # We check for .column because it is a method unique to datascience.Table
        # checking "num_rows" is dangerous because students might manually add it.
        if hasattr(obj, "column") and callable(obj.column): 
            count = obj.num_rows
            first_col = list(obj.column(0)) 
            indices = None 
            
        # Case B: pandas.DataFrame (fallback)
        else: 
            count = len(obj)
            # Handle potential ambiguity if they pass a Series instead of a DataFrame
            if isinstance(obj, pd.Series):
                 first_col = obj.tolist()
                 indices = set(obj.index)
            else:
                # .iloc[:, 0] gets first column, .tolist() ensures it's a python list
                first_col = obj.iloc[:, 0].tolist() 
                indices = set(obj.index)
                
        return count, first_col, indices

    # 1. Extract standardized info from all inputs
    total_rows, total_data, _ = get_info(coordinates)
    train_rows, train_data, train_idx = get_info(train)
    test_rows, test_data, test_idx = get_info(test)

    # --- TEST 1: Check Counts ---
    assert train_rows + test_rows == total_rows, \
        f"Row count mismatch! Train ({train_rows}) + Test ({test_rows}) != Original ({total_rows})."

    # --- TEST 2: Check Shuffle (Content-Based) ---
    assert train_data[:10] != total_data[:10], \
        "The training set matches the original file exactly (unshuffled). You must shuffle *before* splitting."

    # --- TEST 3: Check Overlap (Smart Index Check) ---
    # Only runs if we have indices (Pandas) AND the student didn't reset them.
    if train_idx and test_idx:
        # Check if 0 is in both. If so, they likely reset the index.
        if not (0 in train_idx and 0 in test_idx):
            assert len(train_idx.intersection(test_idx)) == 0, \
                "Your Training and Test sets overlap! Some rows appear in both tables based on their index."