import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from agent import run_agent
from db import Base, engine
from schemas import ChatRequest, ChatResponse

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # create the chat_messages table on a new database
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="AI Agent Chatbot API", lifespan=lifespan)


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    try:
        response = run_agent(req.session_id, req.message)
    except Exception:
        # full details go to the server log, not to the public caller
        logger.exception("chat request failed")
        raise HTTPException(
            status_code=502,
            detail="The assistant could not answer right now. Please try again in a minute.",
        )

    return ChatResponse(response=response)
