from app.loader import load_documents
from app.chunker import chunk_documents
from app.embeddings import get_embedding_model
from app.vector_store_bkp import create_vector_store
from app.rag_chain import create_rag_chain

# Prepare data
docs = load_documents("data/sqs.pdf")
chunks = chunk_documents(docs)
embedding_model = get_embedding_model()
vector_store = create_vector_store(chunks, embedding_model)

# Create RAG chain
rag = create_rag_chain(vector_store)

# Ask a question
question = "What is this document about?"
answer = rag.invoke(question)

print("\n--- ANSWER ---\n")
print(answer)