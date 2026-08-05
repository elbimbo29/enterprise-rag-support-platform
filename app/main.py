from fastapi import FastAPI

app = FastAPI(
    title="Enterprise Multi-Agent RAG Customer Support Platform",
    version="0.1.0",
    description="Production-inspired AI customer support platform powered by Multi-Agent AI and RAG.",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Enterprise Multi-Agent RAG Customer Support Platform"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }