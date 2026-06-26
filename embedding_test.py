from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "Artificial Intelligence",
    "AI",
    "Pizza",
    "Machine Learning"
]

embeddings = model.encode(sentences)

print("Number of embeddings:", len(embeddings))

for i, embedding in enumerate(embeddings):
    print(f"Sentence {i+1}: {len(embedding)} dimensions")