import fitz  # PyMuPDF
from pathlib import Path
from typing import Dict, List

class PDFExtractor:
    """Utility class for extracting text from PDF files.

    The extractor reads each page and returns the text preserving page order.
    """

    def __init__(self, pdf_path: Path):
        self.pdf_path = pdf_path
        if not self.pdf_path.is_file():
            raise FileNotFoundError(f"PDF file not found: {self.pdf_path}")
        if self.pdf_path.suffix.lower() != ".pdf":
            raise ValueError("File must have a .pdf extension")

    def extract_pages(self) -> List[str]:
        """Return a list where each element is the raw text of a page.
        
        Returns:
            List[str]: Text of each page in order.
        """
        doc = fitz.open(str(self.pdf_path))
        pages_text = []
        for page_num in range(doc.page_count):
            page = doc.load_page(page_num)
            text = page.get_text("text")
            pages_text.append(text)
        doc.close()
        return pages_text

    def extract_with_metadata(self) -> List[Dict[str, str]]:
        """Return a list of dictionaries with page number and text.
        
        Returns:
            List[Dict[str, str]]: Each dict contains "page" (1‑based) and "text".
        """
        doc = fitz.open(str(self.pdf_path))
        result = []
        for page_num in range(doc.page_count):
            page = doc.load_page(page_num)
            text = page.get_text("text")
            result.append({"page": str(page_num + 1), "text": text})
        doc.close()
        return result
