from fastapi import FastAPI
from pydantic import BaseModel

from scraper import scrape_recursive
from chunker import chunk_text
from rag import RAGSystem
from generator import generate_answer

app = FastAPI()

rag_system = None


class URLRequest(BaseModel):
    url: str


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "RAG Chatbot Backend is running!"
    }


@app.post("/ingest")
def ingest(request: URLRequest):

    global rag_system

    print("\n========== SCRAPER START ==========")
    print("Website:", request.url)

    # Step 1: Scrape Website
    text = scrape_recursive(
        request.url,
        depth=1
    )

    print("\nText Length:", len(text))

    print("\nFirst 300 Characters:\n")
    print(text[:300])

    # Step 2: Chunking
    chunks = chunk_text(text)

    print("\nTotal Chunks:", len(chunks))

    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i+1}:")
        print(chunk[:100])

    print("\n========== SCRAPER END ==========\n")

    # If no chunks found
    if len(chunks) == 0:
        return {
            "error": "No content found on the website."
        }

    # Step 3: Create RAG System
    rag_system = RAGSystem(chunks)

    return {
        "status": "success",
        "chunks": len(chunks)
    }


@app.post("/ask")
def ask(request: QuestionRequest):

    global rag_system

    if rag_system is None:
        return {
            "error": "Please ingest a website first."
        }

    # Retrieve relevant chunks
    results = rag_system.retrieve(request.question)

    # Combine chunks
    context = "\n".join(results)

    # Generate answer using Gemini
    answer = generate_answer(
        request.question,
        context
    )

    return {
        "answer": answer
    }