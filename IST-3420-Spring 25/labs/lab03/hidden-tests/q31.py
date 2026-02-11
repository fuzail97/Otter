
from otter.test_files import test_case
import numpy as np
from datascience import *
import math

OK_FORMAT = False

name = "q31"
points = 4

@test_case(points=1, hidden=True)
def test_q31_table_type(top_10_movies):
    """
    Test if `top_10_movies` is a datascience Table.
    """
    assert isinstance(top_10_movies, Table), \
        f"Expected type datascience.Table but got {type(top_10_movies)}"

@test_case(points=1, hidden=True)
def test_q31_columns(top_10_movies):
    """
    Test if `top_10_movies` has columns 'Name' and 'Rating'.
    """
    expected_columns = ["Name", "Rating"]
    assert list(top_10_movies.labels) == expected_columns, \
        f"Expected columns {expected_columns} but got {list(top_10_movies.labels)}"

@test_case(points=2, hidden=True)
def test_q31_sample_element(top_10_movies):
    """
    Test if a specific row in `top_10_movies` matches expected values.
    """
    expected_movie_name = "The Shawshank Redemption (1994)"
    expected_rating = 9.2

    actual_movie_name = top_10_movies.column("Name").item(0)
    actual_rating = top_10_movies.column("Rating").item(0)

    assert actual_movie_name == expected_movie_name, \
        f"Expected first movie '{expected_movie_name}', but got '{actual_movie_name}'"
    assert actual_rating == expected_rating, \
        f"Expected rating {expected_rating} for the first movie, but got {actual_rating}"
