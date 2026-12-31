
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

client = genai.Client(api_key=API_KEY)


def generate_answer(
    question: str,
    retrieved_documents: list[dict]
) -> str:

    if not retrieved_documents:
        return (
            "I could not find relevant information "
            "in the provided company documents."
        )

    context_parts = []

    for document in retrieved_documents:
        metadata = document["metadata"]

        context_parts.append(
            f"Source: {metadata['source']}\n"
            f"Page: {metadata['page']}\n"
            f"Content: {document['text']}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are an enterprise document assistant.

Answer the user's question using ONLY the document context below.


MANDATORY CITATION RULES:
1. Every factual statement must have a citation.
2. Each citation must contain exactly ONE source filename
   and exactly ONE page number.
3. Use this exact format:
   [Source: filename, Page: number]
4. Never put two page numbers inside one citation.
5. Never combine citations from different pages.
6. Only cite the page that directly supports the statement.
7. Copy the filename and page number exactly from the context.
8. Never invent a citation.
9. If the context does not contain the answer, say so.
10. Do not use outside knowledge.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Write a clear, concise answer with citations.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        return "The AI model did not return an answer."

    return response.text.strip()


if __name__ == "__main__":
    print("Answer generator module is ready.")
