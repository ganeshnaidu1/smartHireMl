from fastapi import APIRouter, HTTPException
from typing import List

from api.v1.schemas.candidate import CandidateCreate, Candidate
from services.matcher import add_candidate, list_candidates

router = APIRouter()

@router.post("/", response_model=Candidate)
def create_candidate(payload: CandidateCreate):
    created = add_candidate(payload.dict())
    return created

@router.get("/", response_model=List[Candidate])
def get_candidates():
    return list_candidates()
