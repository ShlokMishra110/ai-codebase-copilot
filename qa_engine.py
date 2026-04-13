from langchain_community.llms import Ollama

llm = Ollama(model="llama3")

chat_memory = []

def ask_question(vectorstore, query):
    docs = vectorstore.similarity_search(query, k=5)
    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a code expert.

Context:
{context}

Question:
{query}

Answer clearly:
"""
    return llm.invoke(prompt)


def summarize_repo(vectorstore):
    docs = vectorstore.similarity_search("overall project architecture", k=8)
    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a senior software engineer.

Explain this repository:
- Purpose
- Architecture
- Key modules
- Improvements

Code:
{context}
"""
    return llm.invoke(prompt)


def debug_code(vectorstore, query):
    docs = vectorstore.similarity_search(query, k=5)
    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are an expert debugger.

Find issues and suggest fixes:

Code:
{context}

Query:
{query}
"""
    return llm.invoke(prompt)


def handle_query(vectorstore, query):
    global chat_memory

    history = "\n".join(chat_memory[-4:])

    # FILE MODE
    file_response = ask_about_file(vectorstore, query)
    if file_response:
        mode = "📂 File Analysis"
        response = file_response

    elif "refactor" in query.lower():
        mode = "♻️ Refactor"
        response = refactor_code(vectorstore, query)

    elif "generate" in query.lower() or "create" in query.lower():
        mode = "✍️ Code Generation"
        response = generate_code(query)

    elif "bug" in query.lower() or "fix" in query.lower():
        mode = "🐛 Debug"
        response = debug_code(vectorstore, query)

    elif "summarize" in query.lower():
        mode = "📚 Summary"
        response = summarize_repo(vectorstore)

    else:
        docs = vectorstore.similarity_search(query, k=5)
        context = "\n".join([doc.page_content for doc in docs])

        response = think_and_answer(context, query)
        mode = "🧠 Reasoning"

    chat_memory.append(f"User: {query}")
    chat_memory.append(f"AI: {response}")

    return mode, response
    
def ask_about_file(vectorstore, query):
    filename = None

    for word in query.split():
        if "." in word:
            filename = word.strip()
            break

    if not filename:
        return None

    # manual filtering (STRONGER)
    docs = vectorstore.similarity_search(query, k=20)

    filtered_docs = [
        doc for doc in docs
        if filename in doc.metadata.get("source", "")
    ]

    if not filtered_docs:
        return None

    context = "\n".join([doc.page_content for doc in filtered_docs[:5]])

    prompt = f"""
You are a senior developer.

Explain this file in detail:
- Purpose
- Key functions
- Logic flow
- Issues if any

Code:
{context}
"""
    return llm.invoke(prompt)

def refactor_code(vectorstore, query):
    docs = vectorstore.similarity_search(query, k=5)
    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a senior software engineer.

Refactor the following code:
- Improve readability
- Optimize performance
- Follow best practices

Code:
{context}

Return:
- Improved code
- Explanation of changes
"""
    return llm.invoke(prompt)

def generate_code(query):
    prompt = f"""
You are an expert developer.

Write clean and production-ready code for:

{query}

Follow best practices and add comments.
"""
    return llm.invoke(prompt)

def think_and_answer(context, query):
    prompt = f"""
You are an AI software engineer.

Think step-by-step:
1. Understand the problem
2. Analyze code
3. Decide best solution
4. Answer clearly

Context:
{context}

Question:
{query}
"""
    return llm.invoke(prompt)