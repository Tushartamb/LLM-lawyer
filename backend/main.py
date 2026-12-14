
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pathlib import Path
from backend.rag.rag_chain import get_legal_answer

app = FastAPI(
    title="LegalMind AI",
    description="Personal Indian Legal Case Assistant",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class ChatRequest(BaseModel):
    question: str

# Chat endpoint
@app.post("/")
def chat(request: ChatRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Please enter a legal question."
        )

    try:
        answer = get_legal_answer(question)

        # Convert LangChain response into plain text
        if hasattr(answer, "content"):
            answer = answer.content

        # Handle list responses
        if isinstance(answer, list):
            answer = "\n".join(
                item.get("text", "") if isinstance(item, dict) else str(item)
                for item in answer
            )

        # Ensure answer is a string
        if not isinstance(answer, str):
            answer = str(answer)

        return {
            "status": "success",
            "question": question,
            "answer": answer
        }
            

    except Exception as error:
        print("Error:", error)

        raise HTTPException(
            status_code=500,
            detail="Unable to generate an answer. Check the backend terminal."
        )


# Get main project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Frontend folder location
FRONTEND_DIR = BASE_DIR / "frontend"


# Serve frontend HTML, CSS and JavaScript
# Keep this at the bottom of the file
app.mount(
    "/",
    StaticFiles(
        directory=str(FRONTEND_DIR),
        html=True
    ),
    name="frontend"
)
