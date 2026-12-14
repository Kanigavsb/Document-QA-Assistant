
from pathlib import Path

def load_documents(folder_path):

    documents = []

    folder = Path(folder_path)

    for file in folder.glob("*.txt"):

        content = file.read_text(encoding="utf-8")

        documents.append({
            "source": file.name,
            "text": content
        })

    return documents
