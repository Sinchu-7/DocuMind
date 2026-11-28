import os
from fastapi import APIRouter, UploadFile, File, HTTPException, status
from pathlib import Path

router = APIRouter()

UPLOAD_DIR = Path(__file__).parent.parent / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@router.post("/upload", status_code=status.HTTP_201_CREATED)
async def upload_file(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    file_path = UPLOAD_DIR / file.filename
    try:
        with open(file_path, "wb") as out_file:
            while content := await file.read(1024 * 1024):  # read in chunks
                out_file.write(content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {"filename": file.filename, "detail": "Upload successful"}
