from app.loader import load_documents

docs = load_documents("data/sqs.pdf")

print(f"Total pages loaded: {len(docs)}")
print("\n--- First Page Content ---\n")
print(docs[0].page_content[:1000])
