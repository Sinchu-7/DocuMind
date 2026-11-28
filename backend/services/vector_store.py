import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any

# Initialize ChromaDB client (in-memory for demo; can be persisted via Settings)
_client = chromadb.Client(Settings(chroma_db_impl="duckdb+parquet", persist_directory="./chroma_db"))

def get_collection(name: str = "documents"):
    """Retrieve or create a collection for storing document chunks."""
    if name not in [c.name for c in _client.list_collections()]:
        return _client.create_collection(name=name)
    return _client.get_collection(name=name)

def upsert_chunks(chunks: List[str], metadatas: List[Dict[str, Any]], ids: List[str] | None = None, collection_name: str = "documents"):
    """Insert or update chunks in the vector store.
    
    Args:
        chunks: List of text chunks.
        metadatas: Metadata for each chunk (e.g., source PDF, page number).
        ids: Optional list of IDs; if None, UUIDs will be generated.
        collection_name: Collection identifier.
    """
    collection = get_collection(collection_name)
    if ids is None:
        ids = [str(i) for i in range(len(chunks))]
    collection.add(
        documents=chunks,
        metadatas=metadatas,
        ids=ids,
    )
    return ids

def similarity_search(query: str, top_k: int = 5, collection_name: str = "documents"):
    """Return the top‑k most similar chunks for a query string.
    
    Returns a list of dicts with 'id', 'document', and 'metadata'.
    """
    collection = get_collection(collection_name)
    results = collection.query(
        query_texts=[query],
        n_results=top_k,
    )
    # results is a dict with keys 'ids', 'documents', 'metadatas'
    hits = []
    for i in range(len(results["ids"][0])):
        hits.append({
            "id": results["ids"][0][i],
            "document": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
        })
    return hits
