"""
Temporary test for the LLMService.

Purpose:
    Verify that the LLMService can communicate with
    the configured OpenAI model independently from FastAPI.

This file is for development/testing only.
It will be removed after the integration test.
"""

import asyncio

from app.models.chat import ChatRequest
from app.services.llm_service import LLMService


async def main() -> None:
    """
    Create an LLMService, send a test ChatRequest,
    and print the resulting ChatResponse.
    """

    service = LLMService()

    request = ChatRequest(
        message="Explain what an API is in one simple sentence."
    )

    response = await service.generate_response(request)

    print("\nLLM RESPONSE:")
    print(response.message)


if __name__ == "__main__":
    asyncio.run(main())