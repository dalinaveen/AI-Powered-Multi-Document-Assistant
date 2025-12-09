from langchain_core.documents import Document



def clean_documents(docs):
    cleaned=[]
    for d in docs:
        if isinstance(d,str) and d.strip():
            cleaned.append(d.replace("\n", " ").strip())
    return cleaned

def chunk_documents(cleaned_docs,chunk_size=300,overlap=50):
    chunks=[]
    for doc in cleaned_docs:
        start=0
        while start<len(doc):
            end =start+chunk_size
            chunk =doc[start:end]
            chunks.append(Document(page_content=chunk))
            start=end-overlap
    return chunks
