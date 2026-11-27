import uuid
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from db import init_db, get_menu, get_history, save_message
from llm import build_system_prompt, ask_llm

app = FastAPI(title="Restaurant AI Assistant")


@app.on_event("startup")
def startup():
    init_db()


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=1000)
    session_id: str | None = None


class ChatResponse(BaseModel):
    reply: str
    session_id: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/menu")
def menu():
    return get_menu()


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    session_id = req.session_id or str(uuid.uuid4())

    try:
        menu_items = get_menu()
        system_prompt = build_system_prompt(menu_items)
        history = get_history(session_id)
        reply = ask_llm(system_prompt, history, req.message)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"LLM error: {e}")

    save_message(session_id, "user", req.message)
    save_message(session_id, "assistant", reply)

    return ChatResponse(reply=reply, session_id=session_id)