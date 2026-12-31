from src.matching import match_resume_to_job as match


def test_collapse_cloud_provider_aliases():
    result = match("GCP", "Google Cloud and GCP")
    assert result["requested_count"] == 1 and result["score"] == 100


def test_avoid_matching_java_inside_javascript():
    result = match("JavaScript", "Java")
    assert result["score"] == 0


def test_recognize_punctuation_after_kubernetes_shorthand():
    result = match("Ops (K8s).", "Kubernetes")
    assert result["matched_count"] == 1


def test_treat_postgres_aliases_as_one_requirement():
    result = match("PostgreSQL", "Postgres or PostgreSQL")
    assert result["requested_count"] == result["matched_count"] == 1


def test_avoid_git_matches_inside_github():
    result = match("GitHub", "Git")
    assert result["missing"][0]["skill"] == "Git"
