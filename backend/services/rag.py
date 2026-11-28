from pathlib import Path
from typing import List, Dict, Any

from backend.services.pdf_extractor import PDFExtractor
from backend.services.text_processing import clean_text, chunk_text
from backend.services.embeddings import embed_batch
from backend.services.vector_store import upsert_chunks, similarity_search

# Placeholder LLM function – replace with real LLM integration later
def call_llm(prompt: str) -> str:
    return f"LLM response to: {prompt}"

def ingest_document(pdf_path: str, source_name: str = "unknown") -> List[str]:
    """Extract, clean, chunk, embed, and store a PDF document.
    Returns the IDs of stored chunks.
    """
    extractor = PDFExtractor(Path(pdf_path))
    pages = extractor.extract_pages()
    full_text = " ".join(pages)
    chunks = chunk_text(full_text)
    # Generate embeddings for each chunk (batch)
    embeddings = embed_batch(chunks)  # embeddings not used directly here, stored internally
    metadatas = [{"source": source_name, "chunk_index": i} for i in range(len(chunks))]
    ids = upsert_chunks(chunks, metadatas)
    return ids

def answer_query(query: str, top_k: int = 5) -> Dict[str, Any]:
    """Retrieve relevant chunks, build a prompt, and get an answer from the LLM.
    Returns the answer and source chunks.
    """
    hits = similarity_search(query, top_k=top_k)
    context = "\n\n".join(hit["document"] for hit in hits)
    prompt = f"Context:\n{context}\n\nQuestion: {query}\nAnswer:"
    answer = call_llm(prompt)
    return {"answer": answer, "sources": hits}
