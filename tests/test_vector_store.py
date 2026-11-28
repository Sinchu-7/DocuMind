import pytest
from backend.services.vector_store import upsert_chunks, similarity_search

def test_upsert_and_search():
    # Insert sample chunks
    chunks = ["Hello world", "Goodbye world", "Hello there"]
    metadatas = [{"source": "test", "id": i} for i in range(len(chunks))]
    ids = upsert_chunks(chunks, metadatas, collection_name="test_collection")
    assert len(ids) == 3

    # Search for a term that should match first and third chunk
    results = similarity_search("Hello", top_k=2, collection_name="test_collection")
    # Verify that we get at most 2 results and they contain the query term in context
    assert len(results) <= 2
    for hit in results:
        assert "Hello" in hit["document"]

def test_similarity_search_no_results():
    # Ensure searching an empty collection returns empty list
    results = similarity_search("nothing", top_k=5, collection_name="empty_collection")
    assert results == []
