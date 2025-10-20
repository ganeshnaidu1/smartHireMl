import fitz  # PyMuPDF
from fastapi import UploadFile
from typing import Dict, Any
from services.matcher import add_candidate
from services.ai_service import extract_resume_data

def parse_pdf_resume(file: UploadFile) -> Dict[str, Any]:
    """Extract text from PDF and use AI to parse structured data."""
    contents = file.file.read()
    doc = fitz.open(stream=contents, filetype="pdf")
    text = " ".join(page.get_text() for page in doc)
    
    # Use AI to extract structured data
    extracted = extract_resume_data(text)
    
    # If name is still unknown, use filename
    if extracted.get("name") == "Unknown" or not extracted.get("name"):
        extracted["name"] = file.filename.replace(".pdf", "")
    
    return extracted

def add_candidate_from_parsed(parsed: Dict[str, Any]) -> Dict[str, Any]:
    return add_candidate(parsed)
