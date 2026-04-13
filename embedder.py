from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings


def simple_chunk(text, chunk_size=1000, overlap=200):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


def create_vector_store(docs):
    texts = []
    metadatas = []

    for doc in docs:
        chunks = simple_chunk(doc.page_content)

        for chunk in chunks:
            texts.append(chunk)
            metadatas.append(doc.metadata)

    embeddings = OllamaEmbeddings(model="llama3")

    vectorstore = FAISS.from_texts(
        texts,
        embeddings,
        metadatas=metadatas
    )

    return vectorstore