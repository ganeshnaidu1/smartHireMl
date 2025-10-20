from pydantic import BaseModel
from typing import List, Optional

class CandidateCreate(BaseModel):
    name: str
    email: Optional[str] = ""
    summary: Optional[str] = ""
    skills: List[str] = []
    experience: List[str] = []

class Candidate(CandidateCreate):
    id: int
