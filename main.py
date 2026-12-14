
from document_loader import load_documents
from chunking import chunk_documents
from embeddings import generate_embeddings
from retrieval import retrieve_documents
from guardrails import check_question

import requests
import json
import os

# Get user question
question = input("\nAsk your question: ")

# Step 1: Check guardrails
allowed, message = check_question(question)

if not allowed:
    print("\nGuardrail Response:")
    print(message)

else:
    # Step 2: Load documents
    documents = load_documents("documents")

    # Step 3: Split documents into chunks
    chunks = chunk_documents(documents)

    # Step 4: Generate embeddings
    chunks = generate_embeddings(chunks)

    # Step 5: Retrieve relevant documents
    results = retrieve_documents(question, chunks)

    context = "\n\n".join(
        result["text"] for result in results
    )

    # Step 6: Create prompt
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

    # Step 7: Call Ollama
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

    response_data = response.json()

    # Step 8: Extract answer
    answer = response_data["response"]

    if (
        "not found in the documents" in answer.lower()
        or "not available in the documents" in answer.lower()
    ):
        answer = "The information is not available in the documents."

    # Step 9: Calculate token usage
    prompt_tokens = response_data.get("prompt_eval_count", 0)
    response_tokens = response_data.get("eval_count", 0)

    total_tokens = prompt_tokens + response_tokens

    # Local Ollama API usage has no API charge
    estimated_cost = 0.0

    # Step 10: Save token usage
    usage_record = {
        "model": "llama3.2:1b",
        "prompt_tokens": prompt_tokens,
        "response_tokens": response_tokens,
        "total_tokens": total_tokens,
        "estimated_cost_inr": estimated_cost
    }

    if os.path.exists("usage_results.json"):
        with open("usage_results.json", "r") as file:
            usage_history = json.load(file)
    else:
        usage_history = []

    usage_history.append(usage_record)

    with open("usage_results.json", "w") as file:
        json.dump(usage_history, file, indent=4)

    # Step 11: Display token usage
    print("\n===== TOKEN USAGE =====")
    print("Prompt Tokens:", prompt_tokens)
    print("Response Tokens:", response_tokens)
    print("Total Tokens:", total_tokens)
    print("Estimated API Cost: ₹", estimated_cost)
    print("Model: llama3.2:1b")
    print("Token usage saved to usage_results.json")

    # Step 12: Display answer
    print("\nAnswer:")
    print(answer)

    # Step 13: Display sources
    print("\nSources:")

    shown_sources = set()

    for result in results:
        if result["source"] not in shown_sources:
            print("-", result["source"])
            shown_sources.add(result["source"])

    # Step 14: Display retrieved passages
    print("\nRetrieved Passages:")

    for i, result in enumerate(results):
        print(f"\nPassage {i+1}")
        print("Source:", result["source"])
        print("Similarity:", round(result["score"], 3))
        print("Text:", result["text"])
