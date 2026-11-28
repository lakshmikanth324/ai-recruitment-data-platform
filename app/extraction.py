import re

from app.models import CandidateProfile, Seniority


KNOWN_SKILLS = {
    "python", "sql", "spark", "ray", "airflow", "dagster", "aws",
    "postgresql", "opensearch", "rag", "llm", "genai", "fastapi",
}


def extract_candidate(text: str) -> CandidateProfile:
    """Demo extraction.

    Production implementations should call a structured-output LLM and then
    validate the result against CandidateProfile.
    """
    normalized = re.sub(r"\s+", " ", text).strip()
    lower = normalized.lower()

    skills = sorted({skill for skill in KNOWN_SKILLS if skill in lower})

    experience_match = re.search(r"(\d+(?:\.\d+)?)\s*\+?\s*years", lower)
    years = float(experience_match.group(1)) if experience_match else 0.0

    if years >= 8:
        seniority = Seniority.LEAD
    elif years >= 5:
        seniority = Seniority.SENIOR
    elif years >= 2:
        seniority = Seniority.MID
    else:
        seniority = Seniority.JUNIOR

    name_match = re.search(r"(?:^|Name:\s*)([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)", text)
    name = name_match.group(1) if name_match else "Unknown Candidate"

    summary = normalized[:300]

    return CandidateProfile(
        name=name,
        summary=summary,
        skills=skills,
        years_experience=years,
        seniority=seniority,
    )
