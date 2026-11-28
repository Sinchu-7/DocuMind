import pytest
from pathlib import Path
from backend.services.pdf_extractor import PDFExtractor

def test_pdf_extractor_file_not_found():
    # Use a path that does not exist
    missing_path = Path("nonexistent_file.pdf")
    with pytest.raises(FileNotFoundError):
        PDFExtractor(missing_path)
