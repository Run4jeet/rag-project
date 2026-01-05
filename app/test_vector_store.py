from app.loader import load_documents
from app.chunker import chunk_documents
from app.embeddings import get_embedding_model
from app.vector_store_bkp import create_vector_store

# Load & chunk documents
docs = load_documents("data/sqs.pdf")
chunks = chunk_documents(docs)

# Create embeddings
embedding_model = get_embedding_model()

# Build vector store
vector_store = create_vector_store(chunks, embedding_model)

# Test similarity search
query = "What is this document about?"
results = vector_store.similarity_search(query, k=3)

print("\n--- Similarity Search Results ---\n")
for i, doc in enumerate(results, start=1):
    print(f"Result {i}:")
    print(doc.page_content[:300])
    print("-" * 40)
