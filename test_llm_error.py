"""
============================================================
LLM Service Error Handling Test

Purpose:
    Verify that LLMService correctly converts an unexpected
    provider failure into an application-level LLMServiceError.

This test intentionally replaces the OpenAI client call with
a simulated failure.

This allows us to test our error-handling logic without
changing or exposing real API credentials.

Sprint:
    Sprint 2 – GPT-Powered Support Assistant
============================================================
"""

import asyncio
from unittest.mock import AsyncMock, patch

from app.models.chat import ChatRequest
from app.services.llm_service import LLMService
from app.core.exceptions import LLMServiceError


async def main() -> None:
    """Test the LLMService failure path."""

    service = LLMService()

    request = ChatRequest(
        message="Hello",
    )

    # Simulate a failure from the LLM provider.
    with patch.object(
        service.client.chat.completions,
        "create",
        new=AsyncMock(
            side_effect=Exception("Simulated provider failure")
        ),
    ):

        try:
            await service.generate_response(request)

        except LLMServiceError:
            print("\nSUCCESS")
            print("LLMServiceError was raised correctly.")

        except Exception as exc:
            print("\nFAILED")
            print(
                "Unexpected exception type:",
                type(exc).__name__,
            )
            print("Exception:", exc)

        else:
            print("\nFAILED")
            print(
                "No exception was raised. "
                "The failure path did not execute."
            )


if __name__ == "__main__":
    asyncio.run(main())