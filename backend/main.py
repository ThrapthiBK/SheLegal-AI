
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.legal_knowledge import search_legal_topics


app = FastAPI(
    title="SheLegal AI",
    description="Women's Legal Information and Assistance Platform",
    version="1.0.0"
)


# Frontend and backend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Home endpoint
@app.get("/")
def home():
    return {
        "project": "SheLegal AI",
        "message": "Welcome to SheLegal AI!",
        "status": "Backend is running successfully"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "SheLegal AI backend is connected!"
    }


# Legal question model
class LegalQuestion(BaseModel):
    question: str


# Legal question endpoint
@app.post("/ask")
def ask_legal_question(data: LegalQuestion):

    question = data.question.strip()

    if not question:
        return {
            "answer": "Please enter a valid legal question."
        }

    results = search_legal_topics(question)

    if not results:
        return {
            "question": question,
            "answer": "Sorry, I couldn't find matching information in our current legal knowledge base.",
            "disclaimer": "This is general information, not professional legal advice."
        }

    matched_topics = []

    for topic in results:
        matched_topics.append({
            "title": topic["title"],
            "law": topic["law"],
            "description": topic["description"],
            "source": topic["source"]
        })

    return {
        "question": question,
        "answer": "I found the following information in the SheLegal AI knowledge base.",
        "legal_information": matched_topics,
        "disclaimer": "This is general legal information, not professional legal advice. Please verify the current law and consult a qualified legal professional for advice."
    }
