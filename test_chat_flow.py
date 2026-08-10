"""
Temporary diagnostic script.

Purpose:
    Test the LLMService directly without going through HTTP,
    Swagger, or Uvicorn.

This helps isolate whether the problem is in:
    - FastAPI routing
    - HTTP request handling
    - LLMService
    - OpenAI integration
"""

import asyncio

from app.models.chat import ChatRequest
from app.services.llm_service import LLMService


async def main() -> None:
    """Run a direct LLMService test."""

    service = LLMService()

    request = ChatRequest(
        message="Hello",
    )

    try:
        response = await service.generate_response(request)

        print("\nSUCCESS")
        print("Response:")
        print(response)

    except Exception as exc:
        print("\nERROR")
        print(f"Exception type: {type(exc).__name__}")
        print(f"Exception: {exc}")

        raise


if __name__ == "__main__":
    asyncio.run(main())