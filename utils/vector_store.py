from langchain_community.vectorstores import FAISS
from utils.embeddings import load_embedding_model
def create_vector_store(chunks):

    # Load embedding model
    embedding_model = load_embedding_model()

    # Create FAISS vector database
    vector_store = FAISS.from_texts(
        texts=chunks,
        embedding=embedding_model
    )

    return vector_store