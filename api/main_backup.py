import os
from fastapi import FastAPI
from pydantic import BaseModel

from app.loader import load_documents
from app.chunker import chunk_documents
from app.embeddings import get_embedding_model
from app.vector_store import create_vector_store
from app.rag_chain import create_rag_chain


DATA_PATH = os.getenv("DATA_PATH", "data/sqs.pdf")

app = FastAPI(title="RAG Service")

# ---------- One-time startup ----------

docs = load_documents(DATA_PATH)
chunks = chunk_documents(docs)
embedding_model = get_embedding_model()
vector_store = create_vector_store(chunks, embedding_model)
rag_chain = create_rag_chain(vector_store)


class QuestionRequest(BaseModel):
    question: str


class AnswerResponse(BaseModel):
    answer: str


@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):
    answer = rag_chain.invoke(request.question)
    return AnswerResponse(answer=answer)

@app.get("/health")
def health():
    return {"status": "ok"}