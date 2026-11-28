import json

from app.extraction import extract_candidate


def run(raw_resumes: list[str]) -> list[dict]:
    enriched = []
    for text in raw_resumes:
        profile = extract_candidate(text)
        enriched.append(profile.model_dump())
    return enriched


if __name__ == "__main__":
    resumes = [
        "Name: Rahul Verma. Python and SQL developer with 3 years experience in Airflow.",
        "Name: Priya Menon. Senior GenAI engineer with LLM and RAG experience. 7 years experience.",
    ]
    print(json.dumps(run(resumes), indent=2))
