import re
from rank_bm25 import BM25Okapi
from src.vectorstore.chroma_store import collection


def tokenize(text: str) -> list[str]:
    return re.findall(r"\b\w+\b", text.lower())


def bm25_search(query: str, top_k: int = 5) -> list[dict]:
    """
    Search indexed document chunks using BM25 keyword relevance.
    """

    records = collection.get(
        include=["documents", "metadatas"]
    )

    documents = records["documents"]
    metadatas = records["metadatas"]
    ids = records["ids"]

    if not documents:
        return []

    tokenized_documents = [tokenize(doc) for doc in documents]

    bm25 = BM25Okapi(tokenized_documents)

    scores = bm25.get_scores(tokenize(query))

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )[:top_k]

    results = []

    for idx in ranked_indices:
        results.append({
            "id": ids[idx],
            "text": documents[idx],
            "metadata": metadatas[idx],
            "score": float(scores[idx])
        })

    return results


if __name__ == "__main__":
    question = input("Enter your search query: ")

    results = bm25_search(question)

    for i, result in enumerate(results, start=1):
        print(f"\n--- Result {i} ---")
        print("Source:", result["metadata"]["source"])
        print("Page:", result["metadata"]["page"])
        print("BM25 Score:", round(result["score"], 4))
        print("Text:", result["text"][:500])
