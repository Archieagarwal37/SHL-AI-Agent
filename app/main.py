from fastapi import FastAPI
from app.models import ChatRequest, ChatResponse
from app.brain import analyze_user_message

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to SHL AI Agent"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    conversation = " ".join(
    msg.content
    for msg in request.messages
    if msg.role == "user"
)

    result = analyze_user_message(conversation)

    return ChatResponse(
        reply=result["reply"],
        recommendations=result["recommendations"],
        end_of_conversation=result["end"]
    )