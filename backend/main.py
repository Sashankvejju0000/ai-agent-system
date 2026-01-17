from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import time

from chat_model import chat_response

# ================== APP ==================
app = FastAPI(title="Daily AI Assistant")

# ================== CORS ==================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ================== REQUEST SCHEMA ==================
class ChatRequest(BaseModel):
    goal: str

# ================== HEALTH CHECK ==================
@app.get("/")
def health():
    return {"status": "AI backend running"}

# ================== NORMAL CHAT ==================
@app.post("/chat")
def chat(request: ChatRequest):
    answer = chat_response(request.goal)
    return {
        "message": answer
    }

# ================== STREAMING CHAT ==================
@app.post("/chat-stream")
def chat_stream(request: ChatRequest):
    def generate():
        answer = chat_response(request.goal)
        for word in answer.split(" "):
            yield word + " "
            time.sleep(0.03)  # typing effect

    return StreamingResponse(generate(), media_type="text/plain")
