from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from api.v1.endpoints import candidates, jobs, match, upload

app = FastAPI(title="SmartHireML - Minimal Prototype")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(candidates, prefix="/api/v1/candidates", tags=["candidates"])
app.include_router(jobs, prefix="/api/v1/jobs", tags=["jobs"])
app.include_router(match, prefix="/api/v1/matches", tags=["matches"])
app.include_router(upload, prefix="/api/v1/upload", tags=["upload"])

# Serve static files - mount last to avoid conflicts with API routes
try:
    app.mount("/static", StaticFiles(directory="static"), name="static")
except RuntimeError:
    pass  # Static directory doesn't exist yet

# Redirect root to index.html
from fastapi.responses import FileResponse

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

@app.get("/candidate.html")
def read_candidate():
    return FileResponse("static/candidate.html")

@app.get("/recruiter.html")
def read_recruiter():
    return FileResponse("static/recruiter.html")
