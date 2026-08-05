from fastapi import APIRouter

router = APIRouter()


@router.get("/health", tags=["Health"])
def health():
    return {
        "status": "healthy",
        "service": "Enterprise Multi-Agent RAG Customer Support Platform",
        "version": "0.1.0"
    }