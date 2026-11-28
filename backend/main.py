from fastapi import FastAPI
from fastapi.responses import JSONResponse
from .auth import auth_router
from .documents import documents_router

app = FastAPI(title="DocuMind Backend", version="0.1.0")

@app.get("/health")
async def health_check():
    return JSONResponse(content={"status": "ok"})

# Include routers
app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(documents_router, prefix="/documents", tags=["documents"])
