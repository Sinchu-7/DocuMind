from pydantic import BaseModel
from typing import List, Any

class ChatResponse(BaseModel):
    answer: str
    sources: List[Any]
