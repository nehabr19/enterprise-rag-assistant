from src.embeddings.embedder import generate_embeddings
from src.vectorstore.chroma_store import search_chunks


def semantic_search(query: str, top_k: int = 5) -> list[dict]:
    """
    Retrieve relevant document chunks using semantic similarity.
    """

    query_embedding = generate_embeddings([query])[0]

    results = search_chunks(
        query_embedding=query_embedding,
        top_k=top_k
    )

    retrieved_chunks = []

    for i in range(len(results["ids"][0])):
        retrieved_chunks.append({
            "text": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return retrieved_chunks


if __name__ == "__main__":
    question = input("Ask a question about your company policy: ")

    results = semantic_search(question)

    print("\nRelevant document passages:\n")

    for i, result in enumerate(results, start=1):
        print(f"\n--- Result {i} ---")
        print("Source:", result["metadata"]["source"])
        print("Page:", result["metadata"]["page"])
        print("Distance:", round(result["distance"], 4))
        print("Text:", result["text"][:500])
