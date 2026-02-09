# backend/server.py

from fastapi import FastAPI
from pydantic import BaseModel
from backend.agent import build_agent

app = FastAPI()
agent = build_agent()   # loaded ONCE when server starts


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    result = agent.invoke({"input": req.message})
    return {"response": result["output"]}
