import os ,sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.load_documents import load_documents
from src.clean_chunk import clean_documents,chunk_documents
from src.build_faiss import build_faiss_index

def process_doc():
    docs = load_documents()
    cleaned = clean_documents(docs)
    chunks = chunk_documents(cleaned)
    res =build_faiss_index(chunks)

    return res
    
