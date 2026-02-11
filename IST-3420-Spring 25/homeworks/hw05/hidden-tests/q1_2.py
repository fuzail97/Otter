from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q1_2"
points = 5

@test_case(points=1, hidden=True)
def test_q1_2_num_columns(final_scores):
    """
    Check if 'final_scores' has exactly 3 columns.
    """
    expected_num_columns = 3
    assert final_scores.num_columns == expected_num_columns, \
        f"Expected {expected_num_columns} columns, but got {final_scores.num_columns}."

@test_case(points=1, hidden=True)
def test_q1_2_num_rows(final_scores):
    """
    Check if 'final_scores' has exactly 13 rows.
    """
    expected_num_rows = 13
    assert final_scores.num_rows == expected_num_rows, \
        f"Expected {expected_num_rows} rows, but got {final_scores.num_rows}."

@test_case(points=1, hidden=True)
def test_q1_2_columns_names(final_scores):
    """
    Check if 'final_scores' has the correct column names.
    """
    expected_labels = {"Opponent", "Cal Score", "Opponent Score"}
    assert set(final_scores.labels) == expected_labels, \
        f"Expected columns {expected_labels}, but got {set(final_scores.labels)}."

@test_case(points=2, hidden=True)
def test_q1_2_sample_values(final_scores):
    """
    Check if the expected values exist somewhere in the 'final_scores' table.
    """
    expected_opponent = "North Texas"
    expected_cal_score = 58
    expected_opp_score = 21
    
    matching_rows = final_scores.where("Opponent", expected_opponent) \
                                .where("Cal Score", expected_cal_score) \
                                .where("Opponent Score", expected_opp_score)
    
    assert matching_rows.num_rows > 0, \
        f"Expected to find a row with ('{expected_opponent}', {expected_cal_score}, {expected_opp_score}), but no such row exists."