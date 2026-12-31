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


def test_keep_missing_evidence_on_the_job_side():
    result = match("", "Must know React")
    assert result["missing"] == [{"skill": "React", "job_evidence": "Must know React"}]


def test_ignore_unrequested_experience_in_scoring():
    result = match("Docker Excel SQL Python", "Python")
    assert result["matched_count"] == result["requested_count"] == 1
