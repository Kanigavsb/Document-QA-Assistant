
import requests
import math

def retrieve_documents(question, chunks, top_k=2):

    response = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "nomic-embed-text",
            "input": question
        }
    )

    response.raise_for_status()

    question_embedding = response.json()["embeddings"][0]

    results = []

    for chunk in chunks:

        doc_embedding = chunk["embedding"]

        dot_product = sum(
            a * b for a, b in zip(question_embedding, doc_embedding)
        )

        norm_question = math.sqrt(sum(a * a for a in question_embedding))
        norm_document = math.sqrt(sum(b * b for b in doc_embedding))

        similarity = dot_product / (norm_question * norm_document)

        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "score": similarity
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results[:top_k]
