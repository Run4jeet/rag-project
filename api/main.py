import os
from fastapi import FastAPI
from pydantic import BaseModel

from app.embeddings import get_embedding_model
from app.vector_store import load_vector_store
from app.rag_chain import create_rag_chain

DATA_PATH = os.getenv("DATA_PATH", "data/sqs.pdf")

app = FastAPI(title="RAG Service")

rag_chain = None
rag_ready = False


@app.on_event("startup")
def startup_event():
    """
    SAFE startup:
    - Only LOAD FAISS
    - No heavy native computation
    """
    global rag_chain, rag_ready
    print("Starting API startup...")

    embedding_model = get_embedding_model()
    vector_store = load_vector_store(embedding_model)
    rag_chain = create_rag_chain(vector_store)

    rag_ready = True
    print("RAG ready.")


@app.get("/health")
def health():
    return {
        "status": "ok",
        "rag_ready": rag_ready
    }


class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QuestionRequest):
    if not rag_ready:
        return {"answer": "Service is starting, try again shortly"}

    return {"answer": rag_chain.invoke(request.question)}