from fastapi import APIRouter, UploadFile, File, HTTPException, status
from pathlib import Path
from backend.services.rag import ingest_document

router = APIRouter()

@router.post("/ingest", status_code=status.HTTP_201_CREATED)
async def ingest_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    # Save the uploaded file temporarily
    uploads_dir = Path("./uploads")
    uploads_dir.mkdir(parents=True, exist_ok=True)
    file_path = uploads_dir / file.filename
    try:
        with open(file_path, "wb") as out_file:
            while content := await file.read(1024 * 1024):
                out_file.write(content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    # Run ingestion pipeline
    try:
        ingest_document(str(file_path), source_name=file.filename)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {e}")
    return {"filename": file.filename, "detail": "Ingestion completed"}
