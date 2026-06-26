import os
import uuid

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter
import chromadb

text = ""

for filename in os.listdir("documents"):

    if filename.endswith(".pdf"):

        print("Reading:", filename)

        reader = PdfReader(os.path.join("documents", filename))

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"


splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_text(text)

print("Chunks:", len(chunks))

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

client = chromadb.PersistentClient(path="vector_db")

try:
    client.delete_collection("documents")
except:
    pass

collection = client.get_or_create_collection("documents")

for chunk, embedding in zip(chunks, embeddings):

    collection.add(
        ids=[str(uuid.uuid4())],
        documents=[chunk],
        embeddings=[embedding.tolist()]
    )

print("Done!")