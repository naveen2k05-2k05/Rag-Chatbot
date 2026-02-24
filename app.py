import streamlit as st
import os

from utils.loader import load_document
from utils.chunker import split_documents
from utils.embeddings import get_embedding_model
from utils.vectorstore import create_vectorstore
from utils.retriever import get_relevant_chunks
from utils.llm import get_llm, generate_answer

st.set_page_config(page_title="RAG Chatbot", layout="wide")
st.title("📚 Domain-Specific RAG Chatbot")

uploaded_file = st.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])

if uploaded_file:

    file_path = os.path.join("data", uploaded_file.name)
    os.makedirs("data", exist_ok=True)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("Document uploaded successfully!")

    documents = load_document(file_path)
    chunks = split_documents(documents)
    embedding_model = get_embedding_model()
    vectorstore = create_vectorstore(chunks, embedding_model)

    st.session_state.vectorstore = vectorstore


if "vectorstore" in st.session_state:

    user_query = st.text_input("Ask a question about the document:")

    if user_query:
        retrieved_docs = get_relevant_chunks(
            st.session_state.vectorstore, user_query
        )

        llm = get_llm()
        answer = generate_answer(llm, user_query, retrieved_docs)

        st.subheader("Answer:")
        st.write(answer)

        with st.expander("Retrieved Context"):
            for doc in retrieved_docs:
                st.write(doc.page_content)