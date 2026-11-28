from fastapi import FastAPI

from app.extraction import extract_candidate
from app.models import CandidateProfile, SearchRequest, SearchResult
from app.services import CandidateService

app = FastAPI(
    title="AI Recruitment Data Platform",
    version="0.1.0",
)
service = CandidateService()
service.load_demo_candidates()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/candidates/enrich", response_model=CandidateProfile)
def enrich_candidate(text: str) -> CandidateProfile:
    return extract_candidate(text)


@app.post("/candidates/search", response_model=list[SearchResult])
def search_candidates(request: SearchRequest) -> list[SearchResult]:
    return service.search(request.query, request.limit)
