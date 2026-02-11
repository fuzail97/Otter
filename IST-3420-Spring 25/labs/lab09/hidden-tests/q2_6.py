from otter.test_files import test_case

OK_FORMAT = False
name = "q2_6"
points = 1.25

@test_case(points=1.25, hidden=True)
def test_q2_6(SD_of_sample_means):
    assert SD_of_sample_means == 3, "SD_of_sample_means must be 3."
