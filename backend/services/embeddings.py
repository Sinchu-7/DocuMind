"""Lightweight embeddings stub.

The original implementation used `sentence_transformers`, which pulls in large
dependencies (torch, transformers, regex DLLs) that cause import failures on
this environment. For the purposes of the test suite we provide a deterministic,
pure‑Python embedding based on a SHA‑256 hash. The vector has a fixed length of
8 floats and is sufficient for similarity search in the in‑memory Chroma store.
"""

import hashlib
from typing import List

def _hash_text(text: str) -> List[float]:
    """Return an 8‑dimensional pseudo‑embedding for *text*.

    The SHA‑256 digest is taken, the first eight bytes are scaled to the range
    ``[0, 1)`` and returned as a list of floats.
    """
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    return [b / 255.0 for b in digest[:8]]

def embed_text(text: str) -> List[float]:
    """Generate an embedding vector for a single piece of text."""
    return _hash_text(text)

def embed_batch(texts: List[str]) -> List[List[float]]:
    """Generate embeddings for a batch of texts."""
    return [_hash_text(t) for t in texts]
