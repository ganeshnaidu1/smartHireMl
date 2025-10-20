from fastapi import APIRouter, UploadFile, File, HTTPException
from services.parser import parse_pdf_resume, add_candidate_from_parsed
from api.v1.schemas.candidate import Candidate

router = APIRouter()

@router.post("/", response_model=Candidate)
def upload_resume(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
    parsed = parse_pdf_resume(file)
    candidate = add_candidate_from_parsed(parsed)
    return candidate
