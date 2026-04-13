from langchain_community.llms import Ollama

llm = Ollama(model="llama3")


def summarize_repo(docs):
    context = "\n".join([doc.page_content for doc in docs[:20]])

    prompt = f"""
Summarize this repository:
- Purpose
- Tech stack
- Main components

Code:
{context}
"""
    return llm.invoke(prompt)