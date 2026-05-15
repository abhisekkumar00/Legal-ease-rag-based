"""
embeddings/embedder.py
Generates vector embeddings using sentence-transformers (100% free, runs locally).
Model: all-MiniLM-L6-v2 — fast, good quality, 384 dimensions.
"""

import os
from sentence_transformers import SentenceTransformer

_model = None


def get_model() -> SentenceTransformer:
    """Load model once and cache it."""
    global _model
    if _model is None:
        model_name = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
        print(f"Loading embedding model: {model_name} ...")
        _model = SentenceTransformer(model_name)
        print("Embedding model loaded.")
    return _model


def embed_texts(texts: list[str]) -> list[list[float]]:
    """
    Embed a list of strings.
    Returns list of float vectors.
    """
    model = get_model()
    embeddings = model.encode(texts, show_progress_bar=True, convert_to_list=True)
    return embeddings


def embed_query(query: str) -> list[float]:
    """Embed a single query string."""
    model = get_model()
    return model.encode([query], convert_to_list=True)[0]
