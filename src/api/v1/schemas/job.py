from pydantic import BaseModel
from typing import List, Optional

class JobCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    skills: List[str] = []

class Job(JobCreate):
    id: int
