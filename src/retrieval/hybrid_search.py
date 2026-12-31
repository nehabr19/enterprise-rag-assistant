
from src.retrieval.semantic_search import semantic_search
from src.retrieval.bm25_search import bm25_search


def get_document_id(result: dict) -> str:
    """Create the same ID for a chunk in both retrieval methods."""
    metadata = result["metadata"]

    return (
        f"{metadata['source']}:"
        f"{metadata['page']}:"
        f"{metadata['chunk_id']}"
    )


def hybrid_search(
    query: str,
    top_k: int = 5,
    candidate_k: int = 30,
    rrf_k: int = 60
) -> list[dict]:

    # Retrieve a larger candidate pool from both methods
    semantic_results = semantic_search(
        query,
        top_k=candidate_k
    )

    keyword_results = bm25_search(
        query,
        top_k=candidate_k
    )

    scores = {}
    documents = {}

    # Combine semantic rankings
    for rank, result in enumerate(semantic_results, start=1):
        doc_id = get_document_id(result)

        scores[doc_id] = (
            scores.get(doc_id, 0) + 1 / (rrf_k + rank)
        )

        documents[doc_id] = result

    # Combine keyword rankings
    for rank, result in enumerate(keyword_results, start=1):
        doc_id = get_document_id(result)

        scores[doc_id] = (
            scores.get(doc_id, 0) + 1 / (rrf_k + rank)
        )

        documents[doc_id] = result

    # Sort by combined RRF score
    ranked_ids = sorted(
        scores,
        key=lambda doc_id: scores[doc_id],
        reverse=True
    )

    results = []

    for doc_id in ranked_ids[:top_k]:
        result = documents[doc_id].copy()
        result["rrf_score"] = scores[doc_id]
        results.append(result)

    return results


if __name__ == "__main__":

    question = input("Enter your search query: ")

    results = hybrid_search(
        question,
        top_k=5,
        candidate_k=30
    )

    if not results:
        print("No results found.")
    else:
        for i, result in enumerate(results, start=1):
            print(f"\n--- Result {i} ---")
            print("Source:", result["metadata"]["source"])
            print("Page:", result["metadata"]["page"])
            print("RRF Score:", round(result["rrf_score"], 5))
            print("Text:", result["text"][:500])
