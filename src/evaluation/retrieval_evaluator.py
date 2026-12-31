
from src.evaluation.test_dataset import TEST_QUESTIONS
from src.retrieval.reranked_search import reranked_search


def evaluate_retrieval() -> None:
    total = len(TEST_QUESTIONS)
    successful = 0

    print("\n========== RETRIEVAL EVALUATION ==========")

    for index, test_case in enumerate(TEST_QUESTIONS, start=1):
        question = test_case["question"]
        expected_pages = test_case["expected_pages"]

        results = reranked_search(
            query=question,
            top_k=5
        )

        retrieved_pages = [
            result["metadata"]["page"]
            for result in results
        ]

        found = any(
            page in retrieved_pages
            for page in expected_pages
        )

        if found:
            successful += 1

        print(f"\nTest {index}: {question}")
        print("Expected pages:", expected_pages)
        print("Retrieved pages:", retrieved_pages)
        print("Result:", "PASS" if found else "FAIL")

    accuracy = (successful / total) * 100 if total else 0

    print("\n========== SUMMARY ==========")
    print(f"Successful tests: {successful}/{total}")
    print(f"Retrieval accuracy: {accuracy:.2f}%")


if __name__ == "__main__":
    evaluate_retrieval()
