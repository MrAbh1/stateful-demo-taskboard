"""Stub team-chat endpoint, gated on FEATURE_TEAM_CHAT."""
from fastapi import APIRouter, HTTPException
from app.config import settings

router = APIRouter()


@router.get("/api/v1/chat/health")
def chat_health():
    if not settings.FEATURE_TEAM_CHAT:
        raise HTTPException(404, "team chat is disabled")
    return {"status": "ok"}
