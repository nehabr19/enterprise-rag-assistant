
from sentence_transformers import CrossEncoder


MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"

print("Loading reranking model...")
reranker = CrossEncoder(MODEL_NAME)
print("Reranking model loaded successfully.")


def rerank_results(
    query: str,
    documents: list[dict],
    top_k: int = 5
) -> list[dict]:
    """
    Rerank retrieved document chunks using a cross-encoder.
    """

    if not documents:
        return []

    pairs = [
        (query, document["text"])
        for document in documents
    ]

    scores = reranker.predict(pairs)

    reranked_results = []

    for document, score in zip(documents, scores):
        result = document.copy()
        result["rerank_score"] = float(score)
        reranked_results.append(result)

    reranked_results.sort(
        key=lambda item: item["rerank_score"],
        reverse=True
    )

    return reranked_results[:top_k]


if __name__ == "__main__":
    print("Reranker module is ready.")
