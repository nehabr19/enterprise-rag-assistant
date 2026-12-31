
import time

from src.retrieval.reranked_search import reranked_search
from src.generation.answer_generator import generate_answer
from src.utils.logger import logger


def ask_question(
    question: str,
    chat_history: list[dict] | None = None
) -> dict:

    start_time = time.perf_counter()

    if chat_history is None:
        chat_history = []

    logger.info("Received question: %s", question)

    try:
        # Build conversational context
        conversation_context = ""

        for message in chat_history[-6:]:
            role = message.get("role", "user")
            content = message.get("content", "")

            if content:
                conversation_context += (
                    f"{role.upper()}: {content}\n"
                )

        # Rewrite follow-up questions using conversation history
        retrieval_query = question

        if conversation_context:
            retrieval_query = (
                f"Conversation history:\n{conversation_context}\n"
                f"Current question: {question}"
            )

        # Retrieve relevant documents
        retrieved_documents = reranked_search(
            query=retrieval_query,
            top_k=5
        )

        logger.info(
            "Retrieved %d documents",
            len(retrieved_documents)
        )

        # Generate answer using retrieved documents
        contextual_question = (
            f"Conversation history:\n{conversation_context}\n"
            f"Current question: {question}"
            if conversation_context
            else question
        )

        answer = generate_answer(
            question=contextual_question,
            retrieved_documents=retrieved_documents
        )

        elapsed_time = time.perf_counter() - start_time

        logger.info(
            "Question answered successfully in %.2f seconds",
            elapsed_time
        )

        return {
            "question": question,
            "answer": answer,
            "response_time_seconds": round(elapsed_time, 2),
            "sources": [
                {
                    "source": doc["metadata"]["source"],
                    "page": doc["metadata"]["page"],
                    "rerank_score": doc.get("rerank_score")
                }
                for doc in retrieved_documents
            ]
        }

    except Exception:
        logger.exception("Failed to process question")
        raise


if __name__ == "__main__":
    question = input(
        "Ask a question about your company documents: "
    )

    result = ask_question(question)

    print("\n========== ANSWER ==========")
    print(result["answer"])

    print("\n========== RESPONSE TIME ==========")
    print(result["response_time_seconds"], "seconds")

    print("\n========== SOURCES ==========")

    for source in result["sources"]:
        print(
            f"File: {source['source']} | "
            f"Page: {source['page']} | "
            f"Score: {source['rerank_score']}"
        )
