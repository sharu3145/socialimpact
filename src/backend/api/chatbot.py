from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class QueryInput(BaseModel):
    question: str

@router.post("/")
def ask_question(query: QueryInput):
    # Placeholder for your RAG or vector DB logic
    answer = f"Answer to: {query.question}"
    return {"answer": answer}
