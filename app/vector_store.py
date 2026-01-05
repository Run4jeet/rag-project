from langchain_community.vectorstores import FAISS

FAISS_DIR = "data/faiss_index"


def load_vector_store(embedding_model):
    """
    Load prebuilt FAISS index from disk.
    This must NEVER build or save FAISS.
    """
    return FAISS.load_local(
        FAISS_DIR,
        embedding_model,
        allow_dangerous_deserialization=True
    )