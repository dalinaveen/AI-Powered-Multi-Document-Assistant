import os, sys
import shutil
from langchain_community.vectorstores import FAISS
from src.embeddings import get_embeddings

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def build_faiss_index(chunks):
    try:
        emb = get_embeddings()

        # --- Remove old FAISS index (IMPORTANT) ---
        if os.path.exists("vector_store"):
            shutil.rmtree("vector_store")

        os.makedirs("vector_store", exist_ok=True)

        # --- Build new FAISS index ---
        db = FAISS.from_documents(chunks, embeddings=emb)

        # --- Save new vector store ---
        db.save_local("vector_store")

        return True

    except Exception as e:
        return False, e


def load_faiss_index():
    emb = get_embeddings()
    return FAISS.load_local(
        "vector_store",
        embeddings=emb,
        allow_dangerous_deserialization=True
    )
