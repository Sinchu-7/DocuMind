from sentence_transformers import SentenceTransformer
import numpy as np

# Load a lightweight model; in production you might load once and reuse.
_MODEL_NAME = "all-MiniLM-L6-v2"
_model = SentenceTransformer(_MODEL_NAME)

def embed_text(text: str) -> list[float]:
    """Generate an embedding vector for a single piece of text.
    
    Args:
        text: Input string.
    Returns:
        List of floats representing the embedding.
    """
    # The model returns a numpy array; convert to list for JSON serialization.
    embedding = _model.encode(text, convert_to_numpy=True)
    return embedding.tolist()

def embed_batch(texts: list[str]) -> list[list[float]]:
    """Generate embeddings for a batch of texts.
    
    Args:
        texts: List of strings.
    Returns:
        List of embedding vectors.
    """
    embeddings = _model.encode(texts, convert_to_numpy=True)
    return [vec.tolist() for vec in embeddings]
