6from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.services.rag import answer_query
from backend.models.response import ChatResponse
from backend.services.chat_history import append_entry

router = APIRouter()

class ChatRequest(BaseModel):
    query: str
    top_k: int = 5

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    try:
        result = answer_query(req.query, top_k=req.top_k)
        # Store conversation entry (query and answer) in simple file‑based history
        append_entry({"query": req.query, "answer": result.get("answer", "")})
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

