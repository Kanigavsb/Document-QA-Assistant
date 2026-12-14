
from document_loader import load_documents
from chunking import chunk_documents
from embeddings import generate_embeddings
from retrieval import retrieve_documents
import requests

documents = load_documents("documents")
chunks = chunk_documents(documents)
chunks = generate_embeddings(chunks)

question = input("\nAsk your question: ")

results = retrieve_documents(question, chunks)

context = "\n\n".join(
    result["text"] for result in results
)


prompt = f"""
You are a question answering system.

DOCUMENT:
{context}

QUESTION:
{question}

RULES:
- Answer only the question asked.
- Use only information found in DOCUMENT.
- Give a short and direct answer.
- Do not include unrelated information.
- If the answer is found, NEVER say it is unavailable.
- If the answer is not found, reply with exactly this sentence:
"The information is not available in the documents."
- Do not rephrase this sentence.

ANSWER:
"""


response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.2:1b",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0
        }
    }
)

response.raise_for_status()

answer = response.json()["response"]
if "not found in the documents" in answer.lower() or "not available in the documents" in answer.lower():
    answer = "The information is not available in the documents."

print("\nAnswer:")
print(answer)

print("\nSources:")

shown_sources = set()

for result in results:
    if result["source"] not in shown_sources:
        print("-", result["source"])
        shown_sources.add(result["source"])

print("\nRetrieved Passages:")

for i, result in enumerate(results):

    print(f"\nPassage {i+1}")
    print("Source:", result["source"])
    print("Similarity:", round(result["score"], 3))
    print("Text:", result["text"])
