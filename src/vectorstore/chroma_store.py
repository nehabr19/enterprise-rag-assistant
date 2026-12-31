import chromadb
from pathlib import Path

DB_PATH = "data/vector_db"
COLLECTION_NAME = "enterprise_documents"

Path(DB_PATH).mkdir(parents=True, exist_ok=True)

client = chromadb.PersistentClient(path=DB_PATH)

collection = client.get_or_create_collection(
    name=COLLECTION_NAME,
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks: list[dict], embeddings: list[list[float]]) -> None:
    """
    Store text chunks, embeddings, and metadata in ChromaDB.
    """
    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings must have equal lengths.")

    if not chunks:
        print("No chunks to store.")
        return

    collection.upsert(
        ids=[chunk["id"] for chunk in chunks],
        documents=[chunk["text"] for chunk in chunks],
        embeddings=embeddings,
        metadatas=[chunk["metadata"] for chunk in chunks]
    )

    print(f"Successfully stored {len(chunks)} chunks.")


def search_chunks(query_embedding: list[float], top_k: int = 5) -> dict:
    """
    Retrieve the most semantically similar chunks.
    """
    return collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count())
    )


if __name__ == "__main__":
    print("ChromaDB vector store is ready.")
    print("Collection:", COLLECTION_NAME)
    print("Existing documents:", collection.count())
