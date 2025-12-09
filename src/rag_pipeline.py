import os ,sys
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel,RunnablePassthrough
from langchain_groq import ChatGroq
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.build_faiss import load_faiss_index
from dotenv import load_dotenv

load_dotenv()
GROQ_API_KEY=os.getenv('GROQ_API_KEY')

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model="llama-3.1-8b-instant",
    temperature=0.2)

def creat_assigment_chain():
    db=load_faiss_index()
    try:
        retriver =db.as_retriever()


        prompt=PromptTemplate(
         template="""You are a assistant. Follow these rules:

1. If the user sends a greeting such as "hi", "hello", "hey", or similar:
   - Do NOT use the context.
   - Give only a short friendly introduction about who you are.

2. For all other questions or tasks:
   - Use ONLY the provided context to answer.
   - If the user requests a task (explain, summarize, define, compare, list, clarify, rewrite, etc.), 
     perform that task using ONLY the information found in the context.
   - If the answer is not present in the context, say "I don't know based on the available documents."

3. Never hallucinate or add extra medical details beyond the context.
4. Keep answers short, clear, and helpful.

Context:
{context}

Question:
{question}

Assignment Output:
""",
        input_variables=["context", "question"]
    )

        rag_chain=(
        RunnableParallel(context=retriver,question=RunnablePassthrough())
        |prompt
        |llm
        )

        return rag_chain
    except Exception as e:
        return e

def generate_assigment(topic:str):
    chain=creat_assigment_chain()
    result = chain.invoke(topic)
    return result.content


    
