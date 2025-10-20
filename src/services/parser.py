import fitz  # PyMuPDF
from fastapi import UploadFile
from typing import Dict, Any
from services.matcher import add_candidate

# Minimal PDF text extraction and dummy parsing

def parse_pdf_resume(file: UploadFile) -> Dict[str, Any]:
    contents = file.file.read()
    doc = fitz.open(stream=contents, filetype="pdf")
    text = " ".join(page.get_text() for page in doc)
    # Dummy parse: just store all text as summary
    # TODO: Add real NLP extraction for name, skills, etc.
    return {"name": file.filename, "summary": text, "skills": [], "experience": []}

def add_candidate_from_parsed(parsed: Dict[str, Any]) -> Dict[str, Any]:
    return add_candidate(parsed)
