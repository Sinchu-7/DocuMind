from typing import List


def clean_text(text: str) -> str:
    """Basic cleaning: strip whitespace and normalize spaces.
    
    Args:
        text: Raw string.
    Returns:
        Cleaned string.
    """
    # Remove leading/trailing whitespace and replace multiple spaces/newlines with a single space
    return " ".join(text.strip().split())


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """Split text into overlapping chunks.
    
    Args:
        text: The full document text.
        chunk_size: Number of characters per chunk.
        overlap: Number of characters to overlap between consecutive chunks.
    Returns:
        List of text chunks.
    """
    if chunk_size <= overlap:
        raise ValueError("chunk_size must be larger than overlap")
    cleaned = clean_text(text)
    chunks = []
    start = 0
    while start < len(cleaned):
        end = start + chunk_size
        chunk = cleaned[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks
