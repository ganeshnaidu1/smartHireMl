from typing import List, Dict, Any, Optional
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import threading

_lock = threading.Lock()
_CANDIDATES: List[Dict[str, Any]] = []
_JOBS: List[Dict[str, Any]] = []
_NEXT_ID = {"candidate": 1, "job": 1}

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
        return item

def list_candidates() -> List[Dict[str, Any]]:
    return list(_CANDIDATES)

def add_job(data: Dict[str, Any]) -> Dict[str, Any]:
    with _lock:
        item = dict(data)
        item["id"] = _next("job")
        _JOBS.append(item)
        return item

def list_jobs() -> List[Dict[str, Any]]:
    return list(_JOBS)

def _to_text(obj: Any) -> str:
    if isinstance(obj, str):
        return obj
    if isinstance(obj, dict):
        parts = []
        for k in ("title", "summary", "skills", "experience", "description"):
            v = obj.get(k)
            if not v:
                continue
            if isinstance(v, list):
                parts.append(" ".join(map(str, v)))
            else:
                parts.append(str(v))
        return " ".join(parts)
    return str(obj)

def match_resumes(job: Dict[str, Any], top_k: int = 10) -> List[Dict[str, Any]]:
    candidates = list_candidates()
    if not candidates:
        return []
    corpus = [_to_text(c) for c in candidates]
    job_text = _to_text(job)
    vectorizer = TfidfVectorizer().fit(corpus + [job_text])
    tfidf = vectorizer.transform(corpus + [job_text])
    job_vec = tfidf[-1]
    cand_vecs = tfidf[:-1]
    sims = cosine_similarity(job_vec, cand_vecs).flatten()
    results = []
    for i, score in enumerate(sims):
        results.append({"candidate_id": candidates[i]["id"], "score": float(score), "candidate": candidates[i]})
    results.sort(key=lambda r: r["score"], reverse=True)
    return results[:top_k]
