
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.generation.rag_pipeline import ask_question

app = FastAPI(
    title="Enterprise RAG Assistant API",
    description="Ask questions about company documents.",
    version="1.1.0"
)


class ChatMessage(BaseModel):
    role: str
    content: str


class QuestionRequest(BaseModel):
    question: str
    chat_history: list[ChatMessage] = []


@app.get("/")
def home():
    return {
        "message": "Enterprise RAG Assistant API is running."
    }


@app.post("/ask")
def ask(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        history = [
            message.model_dump()
            for message in request.chat_history
        ]

        result = ask_question(
            question=request.question,
            chat_history=history
        )

        return result

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your question."
        )
