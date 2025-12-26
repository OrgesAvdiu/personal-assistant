import math
from typing import List, Tuple


def cosine_similarity(vec_a: List[float], vec_b: List[float]) -> float:
    """Compute cosine similarity between two vectors."""
    if not vec_a or not vec_b:
        return 0.0
    
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    mag_a = math.sqrt(sum(a * a for a in vec_a))
    mag_b = math.sqrt(sum(b * b for b in vec_b))
    
    if mag_a == 0 or mag_b == 0:
        return 0.0
    
    return dot_product / (mag_a * mag_b)


def find_similar_documents(query_embedding: List[float], documents: List[Tuple[int, List[float], str]], top_k: int = 5) -> List[str]:
    """
    Find top-k similar documents based on cosine similarity.
    
    Args:
        query_embedding: Query vector
        documents: List of (id, embedding, content) tuples
        top_k: Number of top results to return
    
    Returns:
        List of top-k document contents sorted by similarity
    """
    if not documents:
        return []
    
    similarities = [
        (cosine_similarity(query_embedding, doc_emb), content)
        for _, doc_emb, content in documents if doc_emb
    ]
    
    # Sort by similarity descending
    similarities.sort(key=lambda x: x[0], reverse=True)
    
    # Return top-k contents
    return [content for _, content in similarities[:top_k]]
