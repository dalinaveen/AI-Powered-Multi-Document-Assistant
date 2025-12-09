from langchain_huggingface import HuggingFaceEmbeddings

def get_embeddings():
    emb_model =HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

    return emb_model