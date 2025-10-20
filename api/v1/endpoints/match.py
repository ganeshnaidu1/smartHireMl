from fastapi import APIRouter, HTTPException
from typing import List

from services.matcher import match_resumes, list_jobs
from api.v1.schemas.job import Job

router = APIRouter()

@router.get("/{job_id}")
def get_matches(job_id: int, top_k: int = 10):
    jobs = list_jobs()
    job = next((j for j in jobs if j["id"] == job_id), None)
    if not job:
        raise HTTPException(status_code=404, detail="job not found")
    results = match_resumes(job, top_k=top_k)
    return results
