from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.core.database import get_session
# from app.models import User
from app.core.config import get_settings

router = APIRouter()
settings = get_settings()

@router.get("/health")
def health_check():
    return {"status": "healthy", "project": settings.PROJECT_NAME}
