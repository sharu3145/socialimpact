from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import json
import os

app = FastAPI(title="Public Scheme Eligibility Checker & Benefits Navigator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "rag", "data", "schemes")

class UserProfile(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    is_student: Optional[bool] = None
    income: Optional[int] = None
    disability: Optional[bool] = None
    gender: Optional[str] = None
    caste: Optional[str] = None
    location: Optional[str] = None
    occupation: Optional[str] = None

def load_scheme_texts():
    schemes = {}
    for filename in os.listdir(DATA_DIR):
        if filename.endswith(".txt"):
            with open(os.path.join(DATA_DIR, filename), "r", encoding="utf-8") as f:
                schemes[filename.replace(".txt", "")] = f.read()
    return schemes

def match_eligibility(user: UserProfile, schemes: dict) -> List[str]:
    matched = []

    # Example rules—extend as needed
    if user.age is not None and user.age >= 60 and "old_age_pension" in schemes:
        matched.append("old_age_pension")

    if user.is_student and "pm_scholarship" in schemes:
        matched.append("pm_scholarship")

    if user.income is not None and user.income < 200000 and "ayushman_bharat" in schemes:
        matched.append("ayushman_bharat")

    # Add more rule checks here (disability, caste, location, etc.)
    return matched

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/eligibility")
def eligibility(user: UserProfile):
    schemes = load_scheme_texts()
    matched = match_eligibility(user, schemes)
    details = {k: schemes[k] for k in matched}
    return {"eligible_schemes": matched, "details": details}

@app.get("/schemes")
def list_schemes():
    schemes = load_scheme_texts()
    return {"schemes": [{"id": k, "description": v[:240]} for k, v in schemes.items()]}

@app.get("/chat")
def chat(q: str = Query(..., min_length=2), lang: str = "en"):
    # Simple keyword-based response; the RAG module will do better
    schemes = load_scheme_texts()
    q_lower = q.lower()
    hits = [k for k, v in schemes.items() if q_lower in v.lower() or q_lower in k.lower()]
    if hits:
        return {"answer": f"I found relevant schemes: {', '.join(hits)}", "schemes": hits, "lang": lang}
    return {"answer": "I couldn't find a direct match. Try asking about health, pension, or scholarship.", "schemes": [], "lang": lang}
