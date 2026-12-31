from src.matching import match_resume_to_job as match


def test_collapse_cloud_provider_aliases():
    result = match("GCP", "Google Cloud and GCP")
    assert result["requested_count"] == 1 and result["score"] == 100
