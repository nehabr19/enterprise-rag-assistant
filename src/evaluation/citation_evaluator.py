
import re

from src.evaluation.test_dataset import TEST_QUESTIONS
from src.generation.rag_pipeline import ask_question


CITATION_PATTERN = re.compile(
    r"\[Source:\s*(.+?),\s*Page:\s*(\d+)\]"
)


def evaluate_citations() -> None:
    total = len(TEST_QUESTIONS)
    successful = 0

    print("\n========== CITATION ACCURACY EVALUATION ==========")

    for index, test_case in enumerate(TEST_QUESTIONS, start=1):
        result = ask_question(test_case["question"])
        answer = result["answer"]

        expected_pages = test_case["expected_pages"]

        citations = CITATION_PATTERN.findall(answer)

        cited_pages = [
            int(page)
            for _, page in citations
        ]

        valid = (
            bool(cited_pages)
            and all(page in expected_pages for page in cited_pages)
        )

        if valid:
            successful += 1

        print(f"\nTest {index}: {test_case['question']}")
        print("Expected pages:", expected_pages)
        print("Cited pages:", cited_pages)
        print("Result:", "PASS" if valid else "FAIL")

    accuracy = successful / total * 100 if total else 0

    print("\n========== SUMMARY ==========")
    print(f"Successful tests: {successful}/{total}")
    print(f"Expected-page citation rate: {accuracy:.2f}%")


if __name__ == "__main__":
    evaluate_citations()
