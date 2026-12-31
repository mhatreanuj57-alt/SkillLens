from src.matching import match_resume_to_job as match


def test_round_two_matches_out_of_three():
    result = match("Docker, Python", "Docker Python Excel")
    assert result["score"] == 67


def test_avoid_extra_credit_for_repeated_mentions():
    result = match("Python " * 20, "Python and Excel")
    assert result["score"] == 50


def test_retain_the_original_resume_wording():
    result = match("Built on AWS", "Amazon Web Services")
    assert result["matched"][0]["resume_evidence"] == "Built on AWS"
