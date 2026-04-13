import streamlit as st
from repo_loader import clone_repo, load_files
from embedder import create_vector_store
from qa_engine import handle_query
from summarizer import summarize_repo

st.title("🧠 RepoMind – AI Software Engineer")

repo_url = st.text_input("Enter GitHub Repo URL")

if st.button("Analyze Repo"):
    with st.spinner("Cloning and analyzing..."):
        path = clone_repo(repo_url)
        docs = load_files(path)
        vectorstore = create_vector_store(docs)

        st.session_state.vectorstore = vectorstore
        st.session_state.docs = docs

        summary = summarize_repo(docs)

        st.subheader("📄 Repo Summary")
        st.write(summary)


if "vectorstore" in st.session_state:
    query = st.text_input("Ask about the repo")

    if st.button("Ask"):
        mode, response = handle_query(
            st.session_state.vectorstore, query
        )

        st.subheader(f"Mode: {mode}")
        st.write(response)

st.sidebar.title("Modes")
st.sidebar.write([
    "📂 File Analysis",
    "🐛 Debug",
    "♻️ Refactor",
    "✍️ Code Generation",
    "📚 Summary"
])