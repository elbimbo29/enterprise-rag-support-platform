from fastapi import FastAPI

from app.api.v1.router import api_router

app = FastAPI(
    title="Enterprise Multi-Agent RAG Customer Support Platform",
    version="0.1.0",
    description="Production-inspired AI customer support platform powered by Multi-Agent AI and RAG.",
)

app.include_router(api_router)


@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Welcome to Enterprise Multi-Agent RAG Customer Support Platform"
    }