import streamlit as st
import os,sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.calling_build import process_doc
from src.rag_pipeline import generate_assigment


# ---- Footer ----
footer = """
<style>
.footer {
    position: fixed;
    left: 0;
    bottom: 0;
    width: 100%;
    text-align: center;
    padding: 8px;
    color: white;
    background-color: #0E1117;
    font-size: 14px;
}
</style>

<div class="footer">
    Built by Naveen
</div>
"""


st.title(
"📘 AI Assignment Generator"
)

st.sidebar.subheader("📂 Upload Documents")

st.subheader("ASK your requriments.")

uploaded_files = st.sidebar.file_uploader(
    "Upload PDFs, Word, Images, or Text files",
    type=["pdf", "docx", "txt", "jpg", "png"],
    accept_multiple_files=True
)

if uploaded_files:
    for file in uploaded_files:
        save_path=os.path.join('data',file.name)

    with open(save_path,'wb') as f:
        f.write(file.getbuffer())

    st.sidebar.success("Documents uploaded successfully!")
    status=process_doc()
    if status:
        st.sidebar.success("Vector created✅")
    else:
        st.sidebar.error('Vector not created❌')

query = st.text_input(
    "Type your question here:",
    placeholder="e.g., How to book an appointment?"
)

if st.button("Submit"):
    if not query.strip():
        st.warning("Please enter a valid question.")
    else:
        try:
            answer = generate_assigment(query)
            st.success(answer)

        except Exception as e:
            st.error(f"Error while generating answer upload documets ")


st.markdown(footer, unsafe_allow_html=True)