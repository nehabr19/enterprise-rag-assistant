from typing import List


def chunk_pages(
    pages: List[dict],
    chunk_size: int = 500,
    overlap: int = 100
) -> List[dict]:
    """
    Split extracted PDF pages into overlapping text chunks.
    Chunk size and overlap are measured in words.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and smaller than chunk_size")

    chunks = []
    chunk_id = 0

    for page in pages:
        words = page["text"].split()
        start = 0

        while start < len(words):
            end = min(start + chunk_size, len(words))
            chunk_text = " ".join(words[start:end])

            if chunk_text.strip():
                chunks.append({
                    "id": f"chunk_{chunk_id}",
                    "text": chunk_text,
                    "metadata": {
                        **page["metadata"],
                        "chunk_id": chunk_id
                    }
                })
                chunk_id += 1

            if end == len(words):
                break

            start = end - overlap

    return chunks


if __name__ == "__main__":
    print("Text chunker module is ready.")
