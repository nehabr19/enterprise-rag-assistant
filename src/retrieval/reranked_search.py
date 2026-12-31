
from src.retrieval.hybrid_search import hybrid_search
from src.reranking.reranker import rerank_results


def reranked_search(query: str, top_k: int = 5) -> list[dict]:

    # Retrieve a larger candidate pool using hybrid search
    candidates = hybrid_search(
        query,
        top_k=30,
        candidate_k=30
    )

    # Rerank candidates using the cross-encoder
    results = rerank_results(
        query=query,
        documents=candidates,
        top_k=top_k
    )

    return results


if __name__ == "__main__":

    question = input("Enter your search query: ")

    results = reranked_search(question)

    if not results:
        print("No results found.")
    else:
        for i, result in enumerate(results, start=1):
            print(f"\n--- Result {i} ---")
            print("Source:", result["metadata"]["source"])
            print("Page:", result["metadata"]["page"])
            print(
                "Reranking Score:",
                round(result["rerank_score"], 4)
            )
            print("Text:", result["text"][:700])
