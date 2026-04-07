from langchain_community.llms import Ollama

def ask_question(vectorstore, query):
    retriever = vectorstore.as_retriever()

    docs = retriever.get_relevant_documents(query)

    context = "\n".join([doc.page_content for doc in docs])

    llm = Ollama(model="llama3")

    prompt = f"""
    You are a code expert.

    Context:
    {context}

    Question:
    {query}

    Answer clearly:
    """

    return llm.invoke(prompt)