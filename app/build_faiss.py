import os
import sys
sys.path.append("/app")

from app.loader import load_documents
from app.chunker import chunk_documents
from app.embeddings import get_embedding_model
from langchain_community.vectorstores import FAISS


DATA_PATH = os.getenv("DATA_PATH", "data/sqs.pdf")
FAISS_DIR = "data/faiss_index"


def main():
    print("Starting FAISS build process...")
    print(f"PDF path      : {DATA_PATH}")
    print(f"FAISS dir     : {FAISS_DIR}")

    if not os.path.exists(DATA_PATH):
        print(f"ERROR: File not found: {DATA_PATH}")
        sys.exit(1)

    if os.path.exists(FAISS_DIR):
        print("FAISS index already exists. Skipping build.")
        return

    print("Loading documents...")
    documents = load_documents(DATA_PATH)

    print("Chunking documents...")
    chunks = chunk_documents(documents)

    print("Loading embedding model...")
    embedding_model = get_embedding_model()

    print("Creating FAISS index (this may take time)...")
    vector_store = FAISS.from_documents(chunks, embedding_model)

    print("Saving FAISS index to disk...")
    os.makedirs(FAISS_DIR, exist_ok=True)
    vector_store.save_local(FAISS_DIR)

    print("FAISS index built successfully 🎉")


if __name__ == "__main__":
    main()