"""
============================================================
Application Exceptions

Purpose:
    Defines application-level exceptions and registers
    FastAPI exception handlers.

Responsibilities:
    - Define controlled application exceptions.
    - Prevent provider-specific exceptions from leaking
      through the application.
    - Convert application exceptions into safe HTTP responses.

Architecture Position:

    LLM Provider
        │
        ▼
    LLMService
        │
        ▼
    Application Exception
        │
        ▼
    FastAPI Exception Handler
        │
        ▼
    HTTP Response
        │
        ▼
    Client

Sprint:
    Sprint 2 – GPT-Powered Support Assistant
============================================================
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


# ============================================================
# Application Exceptions
# ============================================================


class LLMServiceError(Exception):
    """
    Raised when the LLM service cannot successfully
    complete an AI request.

    This application-level exception prevents the rest of
    the application from depending directly on provider-
    specific exceptions such as OpenAI API errors.
    """

    def __init__(
        self,
        message: str = "The AI service is temporarily unavailable.",
    ) -> None:
        super().__init__(message)


# ============================================================
# Exception Handlers
# ============================================================


async def llm_service_exception_handler(
    request: Request,
    exc: LLMServiceError,
) -> JSONResponse:
    """
    Convert an LLM service failure into a safe HTTP response.

    Technical error details remain in the server logs while
    the client receives a controlled application-level message.
    """

    return JSONResponse(
        status_code=503,
        content={
            "detail": str(exc),
        },
    )


# ============================================================
# Exception Handler Registration
# ============================================================


def register_exception_handlers(app: FastAPI) -> None:
    """
    Register application-level exception handlers with FastAPI.

    Keeping registration here prevents main.py from becoming
    responsible for individual exception implementations.
    """

    app.add_exception_handler(
        LLMServiceError,
        llm_service_exception_handler,
    )