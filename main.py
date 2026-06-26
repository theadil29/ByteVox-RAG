from fastapi import FastAPI
from pydantic import BaseModel

from query import ask_rag

app = FastAPI(title="ByteVox RAG API")


class QueryRequest(BaseModel):
    question: str


@app.get("/")
def home():

    return {
        "message": "ByteVox RAG API Running"
    }


@app.post("/query")
def query(request: QueryRequest):

    result = ask_rag(request.question)

    return {
        "question": request.question,
        "answer": result["answer"],
        "retrieved_chunks": result["context"]
    }