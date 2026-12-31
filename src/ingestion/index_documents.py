from pathlib import Path

from src.ingestion.pdf_loader import load_pdf
from src.chunking.text_chunker import chunk_pages
from src.embeddings.embedder import generate_embeddings
from src.vectorstore.chroma_store import store_chunks


def index_pdf(pdf_path: str):
    print("\n[1/4] Extracting PDF text...")
    pages = load_pdf(pdf_path)
    print(f"Extracted {len(pages)} pages.")

    print("\n[2/4] Creating text chunks...")
    chunks = chunk_pages(pages, chunk_size=500, overlap=100)
    print(f"Created {len(chunks)} chunks.")

    if not chunks:
        print("No text chunks found. Nothing to index.")
        return

    print("\n[3/4] Generating Gemini embeddings...")
    texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(texts)
    print(f"Generated {len(embeddings)} embeddings.")

    print("\n[4/4] Storing chunks in ChromaDB...")
    store_chunks(chunks, embeddings)

    print("\nDocument indexing completed successfully!")


if __name__ == "__main__":
    pdf_folder = Path("data/raw")
    pdf_files = list(pdf_folder.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError("No PDF documents found in data/raw/")

    for pdf_file in pdf_files:
        print(f"\nIndexing: {pdf_file.name}")
        index_pdf(str(pdf_file))
