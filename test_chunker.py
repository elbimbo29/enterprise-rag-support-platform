"""
============================================================
Document Chunker Test

Purpose:
    Verify that document text is correctly divided into
    overlapping chunks.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

from pathlib import Path

from app.rag.document_loader import load_document
from app.rag.chunker import chunk_text


# ============================================================
# Load Document
# ============================================================

document_path = Path(
    "data/documents/refund-policy.txt"
)

content = load_document(document_path)


# ============================================================
# Create Chunks
# ============================================================

chunks = chunk_text(
    content,
    chunk_size=200,
    chunk_overlap=40,
)


# ============================================================
# Display Results
# ============================================================

print(f"\nDOCUMENT LENGTH: {len(content)} characters")
print(f"NUMBER OF CHUNKS: {len(chunks)}")


for index, chunk in enumerate(chunks, start=1):
    print("\n" + "=" * 60)
    print(f"CHUNK {index}")
    print("=" * 60)
    print(chunk)