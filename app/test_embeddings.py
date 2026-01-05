from app.loader import load_documents
from app.chunker import chunk_documents
from app.embeddings import get_embedding_model

docs = load_documents("data/sqs.pdf")
chunks = chunk_documents(docs)

embedding_model = get_embedding_model()

# Embed first chunk
vector = embedding_model.embed_query(chunks[0].page_content)

print(f"Embedding vector length: {len(vector)}")
print("First 10 values:", vector[:10])
