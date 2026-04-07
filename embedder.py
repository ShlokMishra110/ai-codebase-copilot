from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import CharacterTextSplitter

def create_vector_store(docs):
    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    texts = splitter.split_text("\n".join(docs))

    embeddings = OllamaEmbeddings(model="llama3")
    vectorstore = FAISS.from_texts(texts, embeddings)

    return vectorstore