# Enterprise Intelligent Document Assistant

A Python-based application for searching and retrieving information from PDF documents.

## Features

- PDF text extraction and document processing
- Text chunking and embedding generation
- Semantic search using ChromaDB
- Keyword search using BM25
- Hybrid retrieval with Reciprocal Rank Fusion
- Cross-encoder reranking
- Source-based answers with page citations
- FastAPI backend and Streamlit frontend
- Retrieval and citation evaluation
- Conversation history support

## Technology Stack

- **Language:** Python 3.11
- **API:** FastAPI
- **Frontend:** Streamlit
- **Vector Database:** ChromaDB
- **Search:** BM25, semantic search, hybrid retrieval
- **Reranking:** Sentence Transformers
- **Embeddings and Language Model:** OpenAI API
- **PDF Processing:** PyMuPDF

## Project Structure

- `src/ingestion/` – PDF loading and document indexing
- `src/chunking/` – Text chunking
- `src/embeddings/` – Embedding generation
- `src/vectorstore/` – Vector database operations
- `src/retrieval/` – Semantic, keyword, and hybrid search
- `src/reranking/` – Search result reranking
- `src/generation/` – Answer generation and RAG pipeline
- `src/evaluation/` – Retrieval and citation evaluation
- `api/` – FastAPI application
- `frontend/` – Streamlit interface

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/nehabr19/enterprise-rag-assistant.git
   cd enterprise-rag-assistant
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file using `.env.example` and add your API credentials.

5. Run the application:
   ```bash
   uvicorn api.main:app --reload
   ```

   In a separate terminal:
   ```bash
   streamlit run frontend/app.py
   ```

   <img width="1907" height="1072" alt="image" src="https://github.com/user-attachments/assets/84993042-a91a-488a-8fcb-db10a181daa5" />


   <img width="1901" height="1062" alt="image" src="https://github.com/user-attachments/assets/4cfcf727-bf52-45c2-8b5a-ea4f3983de7d" />



## Note

This project was developed as a hands-on implementation of document processing, information retrieval, and API-based application development.
