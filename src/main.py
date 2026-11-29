from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from src.services.rag import load_dataset, get_chatbot_response

app = FastAPI(title="InterviewCoach API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

df = load_dataset()


class ChatRequest(BaseModel):
    message: str
    chat_history: list[dict] = Field(default_factory=list)


@app.get("/")
def home():
    return {"message": "InterviewCoach API is running!"}


@app.post("/chat")
def chat(request: ChatRequest):
    result = get_chatbot_response(
        request.message,
        df,
        request.chat_history
    )

    return {
        "answer": result["answer"],
        "source": result["source"]
    }