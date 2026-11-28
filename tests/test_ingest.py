from fastapi.testclient import TestClient
from backend.main import app
import io

client = TestClient(app)

def test_ingest_pdf_success():
    # Create a simple in‑memory PDF (just dummy bytes, the backend only checks content_type)
    pdf_bytes = b"%PDF-1.4\n%Dummy PDF content"
    files = {"file": ("test.pdf", io.BytesIO(pdf_bytes), "application/pdf")}
    response = client.post("/ingest/ingest", files=files)
    assert response.status_code == 201
    data = response.json()
    assert data["filename"] == "test.pdf"
    assert "Ingestion completed" in data["detail"]

def test_ingest_non_pdf_rejected():
    txt_bytes = b"Just some text"
    files = {"file": ("test.txt", io.BytesIO(txt_bytes), "text/plain")}
    response = client.post("/ingest/ingest", files=files)
    assert response.status_code == 400
    assert response.json()["detail"] == "Only PDF files are allowed"
