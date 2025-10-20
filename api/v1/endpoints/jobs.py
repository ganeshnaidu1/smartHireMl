from fastapi import APIRouter
from typing import List

from api.v1.schemas.job import JobCreate, Job
from services.matcher import add_job, list_jobs

router = APIRouter()

@router.post("/", response_model=Job)
def create_job(payload: JobCreate):
    created = add_job(payload.dict())
    return created

@router.get("/", response_model=List[Job])
def get_jobs():
    return list_jobs()
