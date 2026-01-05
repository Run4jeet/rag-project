from app.loader import load_documents
from app.chunker import chunk_documents

docs = load_documents("data/sqs.pdf")
chunks = chunk_documents(docs)

print(f"Total chunks created: {len(chunks)}")

print("\n--- First Chunk ---\n")
print(chunks[0].page_content[:500])

print("\n--- Second Chunk ---\n")
print(chunks[1].page_content[:500])
