from fastapi import APIRouter
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/health", tags=["Health"])
def health():
    logger.info("Health check requested")

    return {
        "status": "healthy",
        "application": settings.app_name,
        "version": settings.app_version,
    }