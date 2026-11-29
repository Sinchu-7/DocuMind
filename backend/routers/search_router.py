from fastapi import APIRouter, Query, HTTPException, status
from pydantic import BaseModel
from typing import List, Dict, Any
from backend.services.vector_store import similarity_search
import logging

router = APIRouter()
logger = logging.getLogger("documind.search")

class SearchResult(BaseModel):
    id: str
    document: str
    metadata: Dict[str, Any]

class SearchResponse(BaseModel):
    query: str
    top_k: int
    results: List[SearchResult]

@router.get("/search", response_model=SearchResponse, status_code=status.HTTP_200_OK)
async def search_documents(query: str = Query(..., min_length=1), top_k: int = Query(5, ge=1, le=20)):
    """Search the vector store for similar document chunks.
    
    Parameters
    ----------
    query: The search query string.
    top_k: Number of top results to return (default 5, max 20).
    """
    try:
        hits = similarity_search(query, top_k=top_k)
        results = [SearchResult(id=h["id"], document=h["document"], metadata=h["metadata"]) for h in hits]
        return SearchResponse(query=query, top_k=top_k, results=results)
    except Exception as e:
        logger.error(f"Search failed: {e}")
        raise HTTPException(status_code=500, detail="Search operation failed")
