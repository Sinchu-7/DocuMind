from fastapi import APIRouter, UploadFile, File, HTTPException, status
from pathlib import Path
from backend.services.rag import ingest_document
from pydantic import BaseModel
import logging

router = APIRouter()
logger = logging.getLogger("documind.ingest")

class IngestResponse(BaseModel):
    filename: str
    detail: str

@router.post("/ingest", response_model=IngestResponse, status_code=status.HTTP_201_CREATED)
async def ingest_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    uploads_dir = Path("./uploads")
    uploads_dir.mkdir(parents=True, exist_ok=True)
    file_path = uploads_dir / file.filename
    try:
        with open(file_path, "wb") as out_file:
            while content := await file.read(1024 * 1024):
                out_file.write(content)
    except Exception as e:
        logger.error(f"Failed to save uploaded file: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    try:
        ingest_document(str(file_path), source_name=file.filename)
    except Exception as e:
        logger.error(f"Ingestion pipeline failed: {e}")
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {e}")
    return IngestResponse(filename=file.filename, detail="Ingestion completed")
