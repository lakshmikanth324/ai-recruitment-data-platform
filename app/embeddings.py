from functools import lru_cache

import numpy as np


@lru_cache(maxsize=1)
def get_model():
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer("all-MiniLM-L6-v2")


def embed(text: str) -> list[float]:
    return get_model().encode(text, normalize_embeddings=True).tolist()


def cosine_similarity(left: list[float], right: list[float]) -> float:
    a = np.asarray(left)
    b = np.asarray(right)
    return float(np.dot(a, b))
