
from src.evaluation.test_dataset import TEST_QUESTIONS
from src.generation.rag_pipeline import ask_question


def evaluate_answers() -> None:
    total = len(TEST_QUESTIONS)
    successful = 0

    print("\n========== ANSWER EVALUATION ==========")

    for index, test_case in enumerate(TEST_QUESTIONS, start=1):
        question = test_case["question"]
        expected = test_case["expected_answer"]

        result = ask_question(question)
        answer = result["answer"]

        print(f"\nTest {index}: {question}")
        print("Expected answer:", expected)
        print("Generated answer:", answer)

        # Simple manual-review flag, not a semantic accuracy score
        print("Review required: YES")

        successful += 1

    print("\n========== SUMMARY ==========")
    print(f"Answers generated: {successful}/{total}")
    print("All generated answers require manual review.")


if __name__ == "__main__":
    evaluate_answers()
