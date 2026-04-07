from langchain_ollama import OllamaLLM

def summarize_repo(docs):
    text = "\n".join(docs[:20])

    llm = OllamaLLM(model="llama3")

    prompt = f"""
    Summarize this codebase:
    {text}
    """

    return llm.invoke(prompt)