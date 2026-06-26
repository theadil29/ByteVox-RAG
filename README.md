# ByteVox RAG – AI Document Question Answering System

## Overview

This project was developed as part of the ByteVox AI/ML Engineering Internship Technical Assignment.

The application implements a Retrieval-Augmented Generation (RAG) pipeline that answers user questions using information extracted from PDF documents.

## Features

* PDF document ingestion
* Text chunking
* SentenceTransformer embeddings
* ChromaDB vector database
* Semantic retrieval
* FastAPI REST API
* Evaluation script
* Local LLM support using Ollama (Llama 3.2)

## Tech Stack

* Python
* FastAPI
* ChromaDB
* Sentence Transformers
* Ollama
* pypdf
* LangChain Text Splitters

## Project Structure

```text
ByteVox-RAG/
│
├── documents/
├── vector_db/
├── ingest.py
├── query.py
├── main.py
├── evaluate.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/ByteVox-RAG.git
cd ByteVox-RAG
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it:

macOS/Linux

```bash
source venv/bin/activate
```

Windows

```cmd
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Ollama and download the model:

```bash
ollama pull llama3.2
```

Place PDF documents inside the `documents/` folder.

Build the vector database:

```bash
python ingest.py
```

Run the API:

```bash
uvicorn main:app --reload
```

Open Swagger:

```
http://127.0.0.1:8000/docs
```

## API Example

POST `/query`

```json
{
  "question": "Which plan includes API access?"
}
```

Example Response

```json
{
  "answer": "The Professional Plan includes API access.",
  "sources": [
    "pricing.pdf"
  ]
}
```

## Evaluation

Run:

```bash
python evaluate.py
```

## Future Improvements

* Hybrid Search (BM25 + Embeddings)
* Metadata filtering
* Reranking
* Docker deployment
* Authentication
* Streaming responses

## Author

Mohd Adil
