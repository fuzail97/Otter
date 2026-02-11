
from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q32"
points = 4

@test_case(points=1, hidden=True)
def test_q32_table_type(imdb):
    """
    Test if `imdb` is a datascience Table.
    """
    assert isinstance(imdb, Table), \
        f"Expected type datascience.Table but got {type(imdb)}"

@test_case(points=3, hidden=True)
def test_q32_num_rows(imdb):
    """
    Test if `imdb` has 250 rows.
    """
    expected_rows = 250
    actual_rows = imdb.num_rows
    assert actual_rows == expected_rows, \
        f"Expected {expected_rows} rows but got {actual_rows}"

