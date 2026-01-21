# api/eligibility.py
from fastapi import APIRouter
from pydantic import BaseModel
from src.backend.eligibility.rules import get_eligible_schemes  # absolute import

router = APIRouter()

class UserInput(BaseModel):
    age: int
    income: int
    has_family: bool = True

@router.post("/")
def check_eligibility(user: UserInput):
    schemes = get_eligible_schemes(user.dict())
    return {"eligible_schemes": schemes}
