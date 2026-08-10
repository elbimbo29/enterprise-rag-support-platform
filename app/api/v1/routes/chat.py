"""
============================================================
Chat API Routes

Purpose:
    Defines the HTTP endpoints used by the chat API.

Responsibilities:
    - Receive HTTP requests from clients.
    - Accept validated ChatRequest objects.
    - Delegate AI processing to the LLM Service.
    - Return ChatResponse objects.

Architecture Position:

    Frontend
        │
        │ POST /chat
        ▼
    FastAPI Router
        │
        ▼
    ChatRequest
        │
        ▼
    LLMService
        │
        ▼
    ChatResponse
        │
        ▼
    Frontend

Design Principle:
    The route handles HTTP concerns and delegates
    AI-specific logic to the service layer.

Sprint:
    Sprint 2 – GPT-Powered Support Assistant
============================================================
"""
from fastapi import APIRouter
from app.models.chat import ChatRequest, ChatResponse
from app.services.llm_service import LLMService
from app.rag.embeddings import EmbeddingService
from app.rag.retriever import Retriever
from app.rag.vector_store import VectorStore

# ============================================================
# Router Configuration
# ============================================================

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)


# ============================================================
# Service Initialization
# ============================================================

llm_service = LLMService()

embedding_service = EmbeddingService()

vector_store = VectorStore()

retriever = Retriever(
    embedding_service=embedding_service,
    vector_store=vector_store,
    top_k=2,
)

# ============================================================
# Chat Endpoint
# ============================================================

@router.post(
    "",
    response_model=ChatResponse,
)
async def chat(request: ChatRequest) -> ChatResponse:

    context = await retriever.retrieve(
        request.message
    )

    response = await llm_service.generate_response(
        request,
        context=context,
    )

    return response