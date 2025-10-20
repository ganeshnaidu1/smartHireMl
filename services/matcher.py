from typing import List, Dict, Any, Optional
import threading
import json
import os
from services.ai_service import calculate_match_score

_lock = threading.Lock()
_CANDIDATES: List[Dict[str, Any]] = []
_JOBS: List[Dict[str, Any]] = []
_NEXT_ID = {"candidate": 1, "job": 1}

# Persistence file paths
CANDIDATES_FILE = "data/candidates.json"
JOBS_FILE = "data/jobs.json"

def _ensure_data_dir():
    os.makedirs("data", exist_ok=True)

def _save_candidates():
    _ensure_data_dir()
    with open(CANDIDATES_FILE, 'w') as f:
        json.dump(_CANDIDATES, f, indent=2)

def _save_jobs():
    _ensure_data_dir()
    with open(JOBS_FILE, 'w') as f:
        json.dump(_JOBS, f, indent=2)

def _load_data():
    global _CANDIDATES, _JOBS, _NEXT_ID
    _ensure_data_dir()
    
    if os.path.exists(CANDIDATES_FILE):
        with open(CANDIDATES_FILE, 'r') as f:
            _CANDIDATES = json.load(f)
            if _CANDIDATES:
                _NEXT_ID["candidate"] = max(c["id"] for c in _CANDIDATES) + 1
    
    if os.path.exists(JOBS_FILE):
        with open(JOBS_FILE, 'r') as f:
            _JOBS = json.load(f)
            if _JOBS:
                _NEXT_ID["job"] = max(j["id"] for j in _JOBS) + 1

# Load data on startup
_load_data()

def _next(kind: str) -> int:
    with _lock:
        n = _NEXT_ID[kind]
        _NEXT_ID[kind] += 1
        return n

def add_candidate(data: Dict[str, Any]) -> Dict[str, Any]:
    with _lock:
        item = dict(data)
        item["id"] = _next("candidate")
        _CANDIDATES.append(item)
        _save_candidates()
        return item

def list_candidates() -> List[Dict[str, Any]]:
    return list(_CANDIDATES)

def add_job(data: Dict[str, Any]) -> Dict[str, Any]:
    with _lock:
        item = dict(data)
        item["id"] = _next("job")
        _JOBS.append(item)
        _save_jobs()
        return item

def list_jobs() -> List[Dict[str, Any]]:
    return list(_JOBS)

def match_resumes(job: Dict[str, Any], top_k: int = 10) -> List[Dict[str, Any]]:
    """Use AI to match candidates to job and return top matches."""
    candidates = list_candidates()
    if not candidates:
        return []
    
    results = []
    for candidate in candidates:
        # Use AI to calculate match score
        score = calculate_match_score(candidate, job)
        results.append({
            "candidate_id": candidate["id"],
            "score": float(score),
            "candidate": candidate
        })
    
    results.sort(key=lambda r: r["score"], reverse=True)
    return results[:top_k]
