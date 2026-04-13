import os
from git import Repo
from langchain_core.documents import Document


def clone_repo(repo_url):
    repo_path = "repo"

    if os.path.exists(repo_path):
        return repo_path

    Repo.clone_from(repo_url, repo_path)
    return repo_path


def load_files(repo_path):
    docs = []
    allowed_extensions = [".py", ".js", ".java", ".cpp", ".ts"]

    for root, _, files in os.walk(repo_path):
        for file in files:
            if any(file.endswith(ext) for ext in allowed_extensions):
                path = os.path.join(root, file)

                try:
                    with open(path, "r", encoding="utf-8") as f:
                        content = f.read()

                    docs.append(
                        Document(
                            page_content=content,
                            metadata={"source": path}
                        )
                    )
                except:
                    continue

    return docs