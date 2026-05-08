from fastapi import APIRouter, HTTPException
from requests import RequestException

from app.core.config import settings
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.llm.ollama_client import OllamaClient


router = APIRouter()
ollama_client = OllamaClient()


@router.get("/health")
def health_check() -> dict:
    return {
        "status": "ok",
        "ollama_base_url": settings.ollama_base_url,
        "model": settings.ollama_model,
    }


@router.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    try:
        reply = ollama_client.generate(payload.message)
        return ChatResponse(response=reply, model=settings.ollama_model)
    except RequestException as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Failed to reach Ollama at {settings.ollama_base_url}: {exc}",
        ) from exc
