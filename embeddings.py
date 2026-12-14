
import requests

def generate_embeddings(chunks):

    texts = [chunk["text"] for chunk in chunks]

    response = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "nomic-embed-text",
            "input": texts
        }
    )

    response.raise_for_status()

    embeddings = response.json()["embeddings"]

    for i in range(len(chunks)):
        chunks[i]["embedding"] = embeddings[i]

    return chunks
