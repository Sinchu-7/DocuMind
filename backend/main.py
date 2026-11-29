from fastapi import FastAPI
from fastapi.responses import JSONResponse
from .routers.auth_router import router as auth_router
from .routers.documents_router import router as documents_router
from .routers.ingest_router import router as ingest_router
from .routers.chat_router import router as chat_router
from .routers.search_router import router as search_router

app = FastAPI(title="DocuMind Backend", version="0.1.0")

@app.get("/health")
async def health_check():
    return JSONResponse(content={"status": "ok"})

# Include routers
app.include_router(search_router, prefix="/search", tags=["search"])
app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(documents_router, prefix="/documents", tags=["documents"])
app.include_router(chat_router, prefix="/chat", tags=["chat"])
