from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.services.rag import answer_query

router = APIRouter()

class ChatRequest(BaseModel):
    query: str
    top_k: int = 5

@router.post("/chat")
async def chat_endpoint(req: ChatRequest):
    try:
        result = answer_query(req.query, top_k=req.top_k)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
