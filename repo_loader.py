import os
from git import Repo

def clone_repo(repo_url, path="repo"):
    if os.path.exists(path):
        return path
    Repo.clone_from(repo_url, path)
    return path


def load_files(repo_path):
    code_files = []
    for root, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith((".py", ".js", ".java", ".cpp", ".txt", ".md")):
                try:
                    with open(os.path.join(root, file), "r", encoding="utf-8") as f:
                        code_files.append(f.read())
                except:
                    pass
    return code_files