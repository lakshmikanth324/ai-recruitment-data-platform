from app.extraction import extract_candidate


def test_extract_skills():
    profile = extract_candidate(
        "Name: John Doe. Python, SQL and Spark engineer with 5 years experience."
    )

    assert "python" in profile.skills
    assert "sql" in profile.skills
    assert "spark" in profile.skills
    assert profile.years_experience == 5


def test_schema_validation():
    profile = extract_candidate("Python developer")
    assert profile.name
    assert isinstance(profile.skills, list)
