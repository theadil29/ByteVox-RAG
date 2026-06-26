import chromadb
import ollama
from sentence_transformers import SentenceTransformer

# Embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# ChromaDB
client = chromadb.PersistentClient(path="vector_db")
collection = client.get_collection("documents")


def ask_rag(question):

    embedding = embedding_model.encode(question)

    results = collection.query(
        query_embeddings=[embedding.tolist()],
        n_results=3
    )

    context = "\n\n".join(results["documents"][0])

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY from the context below.

If the answer is not present, reply:

"I couldn't find that information."

Context:

{context}

Question:

{question}

Answer:
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "answer": response["message"]["content"],
        "context": results["documents"][0]
    }