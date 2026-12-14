# Document Q&A Assistant – RAG System

## Project Overview
This project is a Retrieval-Augmented Generation (RAG) based Document Q&A Assistant. It answers user questions using information retrieved from local text documents.

The system retrieves relevant document sections, generates answers using a local LLM, and avoids making up answers when the required information is unavailable.

## Features
- Load text documents from a folder.
- Split documents into smaller sections.
- Generate embeddings using Ollama.
- Retrieve relevant passages using cosine similarity.
- Generate answers using Llama 3.2.
- Display retrieved passages and source filenames.
- Handle questions when information is missing from documents.

## Technologies Used
- Python
- Ollama
- Llama 3.2 (1B)
- nomic-embed-text
- Requests

## Project Structure
```text
Document-QA-Assistant/
├── documents/
│   └── college_info.txt
├── chunking.py
├── document_loader.py
├── embeddings.py
├── retrieval.py
├── main.py
├── requirements.txt
└── README.md
```

## Setup Instructions

1. Install Python.
2. Install Ollama.
3. Download the required models:

```bash
ollama pull llama3.2:1b
ollama pull nomic-embed-text
```

4. Install Python dependencies:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
python main.py
```

## Sample Questions

**Question:** What are the library facilities?

**Answer:** The library facilities are textbooks, reference books, journals, and digital learning resources.

**Question:** What is the hostel fee?

**Answer:** The information is not available in the documents.

## Limitations
- Currently supports TXT documents.
- Uses locally installed Ollama models.
- Answer quality depends on the available documents and language model.

## Author
AI & Generative AI Assignment – Level 3