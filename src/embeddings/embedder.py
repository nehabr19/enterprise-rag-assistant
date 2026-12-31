import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL_NAME = os.getenv("EMBEDDING_MODEL", "gemini-embedding-001")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=api_key)


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """
    Generate embeddings using Google's Gemini embedding model.
    """
    if not texts:
        return []

    embeddings = []

    for text in texts:
        response = client.models.embed_content(
            model=MODEL_NAME,
            contents=text
        )

        embeddings.append(response.embeddings[0].values)

    return embeddings


if __name__ == "__main__":
    print("Gemini embedding module is ready.")
