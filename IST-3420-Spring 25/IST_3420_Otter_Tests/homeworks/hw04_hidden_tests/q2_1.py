from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q2_1"
points = 4



@test_case(points=1, hidden=True)
def test_q2_1_columns(job_titles):
    """
    Check if job_titles has the correct columns.
    """
    expected_columns = {"Organization Group", "Jobs"}
    assert set(job_titles.labels) == expected_columns, \
        f"Expected columns {expected_columns}, but got {set(job_titles.labels)}"

@test_case(points=1, hidden=True)
def test_q2_1_num_rows(job_titles):
    """
    Check if job_titles has exactly 6 rows.
    """
    expected_rows = 6
    assert job_titles.num_rows == expected_rows, \
        f"Expected {expected_rows} rows, but got {job_titles.num_rows}"

@test_case(points=2, hidden=True)
def test_q2_1_contains_culture_recreation(job_titles):
    """
    Check if 'Culture & Recreation' exists in the Organization Group column.
    """
    org_group = "Culture & Recreation"
    assert org_group in job_titles.column("Organization Group"), \
        f"Expected '{org_group}' to be in the Organization Group column, but it was not found."
