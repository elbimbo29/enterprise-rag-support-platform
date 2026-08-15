import asyncio

from app.rag.embeddings import EmbeddingService
from app.rag.vector_store import VectorStore
from app.rag.retriever import Retriever


async def main() -> None:

    embedding_service = EmbeddingService()

    vector_store = VectorStore()

    retriever = Retriever(
        embedding_service=embedding_service,
        vector_store=vector_store,
        top_k=3,
    )

    results = await retriever.retrieve_with_metadata(
        "Can I get a refund for an international order?"
    )

    print("\nRETRIEVED RESULTS:\n")

    for result in results:
        print("=" * 60)
        print(f"CHUNK ID: {result['chunk_id']}")
        print("CONTENT:")
        print(result["content"])


if __name__ == "__main__":
    asyncio.run(main())