import os
import threading
from fastapi import FastAPI
from pydantic import BaseModel

from app.loader import load_documents
from app.chunker import chunk_documents
from app.embeddings import get_embedding_model
from app.vector_store import create_vector_store
from app.rag_chain import create_rag_chain

DATA_PATH = os.getenv("DATA_PATH", "data/sqs.pdf")

app = FastAPI(title="RAG Service")

rag_chain = None
rag_ready = False
rag_lock = threading.Lock()


def init_rag_once():
    global rag_chain, rag_ready
    with rag_lock:
        if rag_ready:
            return

        print("Starting RAG initialization (lazy)...")

        docs = load_documents(DATA_PATH)
        chunks = chunk_documents(docs)
        embedding_model = get_embedding_model()
        vector_store = create_vector_store(chunks, embedding_model)
        rag_chain = create_rag_chain(vector_store)

        rag_ready = True
        print("RAG initialization completed.")


class QuestionRequest(BaseModel):
    question: str


@app.get("/health")
def health():
    return {
        "status": "ok",
        "rag_ready": rag_ready
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):
    if not rag_ready:
        # fire init in background on first request
        threading.Thread(target=init_rag_once).start()
        return {"answer": "Service is warming up, try again shortly"}

    return {"answer": rag_chain.invoke(request.question)}