import logging
from app.core.logging import configure_logging
from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.router import api_router
from app.core.lifespan import lifespan
from app.core.exceptions import register_exception_handlers
from app.api.v1.routes.chat import router as chat_router

from fastapi import Request
from fastapi.responses import JSONResponse
from app.core.exceptions import LLMServiceError

configure_logging()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Production-inspired AI customer support platform powered by Multi-Agent AI and RAG.",
    lifespan=lifespan,
)
register_exception_handlers(app)
app.include_router(api_router)
app.include_router(chat_router)


@app.get("/", tags=["Root"])
def root():
    logger.info("Root endpoint accessed")

    return {
        "message": "Welcome to Enterprise Multi-Agent RAG Customer Support Platform"
    }

@app.exception_handler(LLMServiceError)
async def llm_service_exception_handler(
    request: Request,
    exc: LLMServiceError,
) -> JSONResponse:
    """
    Convert an LLM service failure into a safe HTTP response.

    Technical details remain in the server logs while the
    client receives a controlled application-level message.
    """

    return JSONResponse(
        status_code=503,
        content={
            "detail": str(exc),
        },
    )

logger = logging.getLogger(__name__)
logger.info("Starting Enterprise Multi-Agent RAG Customer Support Platform")

