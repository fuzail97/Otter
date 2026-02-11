from otter.test_files import test_case
import numpy as np
from datascience import *

OK_FORMAT = False

name = "q41"
points = 4

@test_case(points=1, hidden=True)
def test_q41_type(above_eight):
    assert isinstance(above_eight, Table)

@test_case(points=1.5, hidden=True)
def test_q41_num_rows(above_eight):
    assert above_eight.num_rows == 20

@test_case(points=1.5, hidden=True)
def test_q41_grand_budapest(above_eight):
    sorted_table = above_eight.sort(0)
    assert sorted_table.take([15]).column("Title").item(0) == "The Grand Budapest Hotel"
