from enum import Enum

from pydantic import BaseModel, Field


class Seniority(str, Enum):
    INTERN = "intern"
    JUNIOR = "junior"
    MID = "mid"
    SENIOR = "senior"
    LEAD = "lead"


class CandidateProfile(BaseModel):
    name: str = Field(min_length=1)
    summary: str = ""
    skills: list[str] = Field(default_factory=list)
    years_experience: float = Field(default=0, ge=0)
    seniority: Seniority = Seniority.MID
    location: str | None = None


class SearchRequest(BaseModel):
    query: str = Field(min_length=2)
    limit: int = Field(default=5, ge=1, le=50)


class SearchResult(BaseModel):
    candidate: CandidateProfile
    score: float
