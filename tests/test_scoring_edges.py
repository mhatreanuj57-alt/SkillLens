from src.matching import match_resume_to_job as match


def test_round_two_matches_out_of_three():
    result = match("Docker, Python", "Docker Python Excel")
    assert result["score"] == 67
