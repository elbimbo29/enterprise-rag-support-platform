"""
============================================================
FastAPI Chat Error Handling Test

Purpose:
    Verify that an LLMServiceError raised by the service
    layer is correctly converted into an HTTP 503 response
    by the FastAPI exception handler.

This test does NOT call OpenAI.

Instead, it replaces the real LLMService with a simulated
failing service.

Architecture Tested:

    HTTP Request
        │
        ▼
    FastAPI Route
        │
        ▼
    Simulated LLM Failure
        │
        ▼
    LLMServiceError
        │
        ▼
    FastAPI Exception Handler
        │
        ▼
    HTTP 503 Response

Sprint:
    Sprint 2 – GPT-Powered Support Assistant
============================================================
"""

from fastapi.testclient import TestClient

from app.main import app
from app.api.v1.routes import chat
from app.core.exceptions import LLMServiceError


# ============================================================
# Simulated Failing Service
# ============================================================

class FailingLLMService:
    """
    Simulates an LLM service failure.

    This allows us to test the FastAPI error-handling path
    without making a real request to the LLM provider.
    """

    async def generate_response(self, request):
        """
        Always raise an application-level LLMServiceError.
        """

        raise LLMServiceError()


# ============================================================
# Test
# ============================================================

def main() -> None:
    """
    Send a request through the actual FastAPI application
    and verify that the exception handler returns HTTP 503.
    """

    # Replace the real service with our simulated failing service.
    chat.llm_service = FailingLLMService()

    # Create a test client for the FastAPI application.
    client = TestClient(app)

    response = client.post(
        "/chat",
        json={
            "message": "Hello",
        },
    )

    print("\nHTTP STATUS:")
    print(response.status_code)

    print("\nRESPONSE BODY:")
    print(response.json())

    # Verify the expected error response.
    if response.status_code == 503:
        print("\nSUCCESS")
        print("FastAPI correctly converted LLMServiceError into HTTP 503.")

    else:
        print("\nFAILED")
        print(
            "Expected HTTP 503 but received:",
            response.status_code,
        )


if __name__ == "__main__":
    main()