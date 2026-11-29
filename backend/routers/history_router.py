from fastapi import APIRouter
from backend.services.chat_history import load_history
from pydantic import BaseModel
from typing import List, Dict

router = APIRouter()

class HistoryEntry(BaseModel):
    query: str
    answer: str

class HistoryResponse(BaseModel):
    history: List[HistoryEntry]

@router.get("/history", response_model=HistoryResponse)
async def get_history():
    entries = load_history()
    # Ensure each entry contains required fields
    formatted = [HistoryEntry(query=e.get("query", ""), answer=e.get("answer", "")) for e in entries]
    return HistoryResponse(history=formatted)
