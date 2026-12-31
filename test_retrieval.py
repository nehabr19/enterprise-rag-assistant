from src.retrieval.reranked_search import reranked_search

question = "What is the company policy manual called?"

results = reranked_search(question, top_k=5)

for result in results:
    print("\n" + "=" * 50)
    print("PAGE:", result["metadata"]["page"])
    print("SCORE:", result["rerank_score"])
    print("TEXT:")
    print(result["text"])