import json
from pathlib import Path

from app.embeddings import cosine_similarity, embed
from app.models import CandidateProfile, SearchResult


class CandidateService:
    def __init__(self) -> None:
        self._candidates: list[tuple[CandidateProfile, list[float]]] = []

    def load_demo_candidates(self) -> None:
        path = Path("data/candidates.json")
        if not path.exists():
            return

        records = json.loads(path.read_text())
        for record in records:
            candidate = CandidateProfile(**record)
            searchable = f"{candidate.summary} {' '.join(candidate.skills)}"
            self._candidates.append((candidate, embed(searchable)))

    def add(self, candidate: CandidateProfile) -> None:
        searchable = f"{candidate.summary} {' '.join(candidate.skills)}"
        self._candidates.append((candidate, embed(searchable)))

    def search(self, query: str, limit: int) -> list[SearchResult]:
        query_embedding = embed(query)
        ranked = [
            SearchResult(
                candidate=candidate,
                score=cosine_similarity(query_embedding, embedding),
            )
            for candidate, embedding in self._candidates
        ]
        ranked.sort(key=lambda result: result.score, reverse=True)
        return ranked[:limit]
