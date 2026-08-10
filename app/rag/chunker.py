"""
============================================================
Document Chunker

Purpose:
    Splits loaded document text into meaningful chunks for
    downstream RAG processing.

Responsibilities:
    - Receive raw document text.
    - Prefer natural paragraph boundaries.
    - Enforce a maximum chunk size.
    - Preserve optional overlap between chunks.
    - Return the resulting text chunks.

Architecture Position:

    Document Loader
          │
          ▼
      Raw Text
          │
          ▼
       Chunker
          │
          ▼
   Meaningful Chunks
          │
          ▼
      Embeddings

Design Principle:
    Chunking should preserve semantic boundaries whenever
    possible instead of arbitrarily splitting text.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

import re


def chunk_text(
    text: str,
    chunk_size: int = 200,
    chunk_overlap: int = 40,
) -> list[str]:
    """
    Split document text into paragraph-aware chunks.

    The chunker first attempts to preserve paragraph boundaries.
    If a paragraph is larger than the maximum chunk size, it is
    split further without exceeding the configured limit.

    Args:
        text:
            Complete document text.

        chunk_size:
            Maximum number of characters in a chunk.

        chunk_overlap:
            Number of characters carried from the previous
            chunk when a large paragraph must be split.

    Returns:
        A list of text chunks.
    """

    if chunk_size <= 0:
        raise ValueError(
            "chunk_size must be greater than zero."
        )

    if chunk_overlap < 0:
        raise ValueError(
            "chunk_overlap cannot be negative."
        )

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be smaller than chunk_size."
        )

    # Normalize line endings and split the document into
    # paragraphs using blank lines as boundaries.
    paragraphs = re.split(
        r"\n\s*\n",
        text.strip(),
    )

    chunks: list[str] = []
    current_chunk = ""

    for paragraph in paragraphs:
        paragraph = paragraph.strip()

        if not paragraph:
            continue

        # If the paragraph fits into the current chunk,
        # append it while preserving a paragraph boundary.
        if current_chunk:
            candidate = f"{current_chunk}\n\n{paragraph}"

            if len(candidate) <= chunk_size:
                current_chunk = candidate
                continue

            chunks.append(current_chunk)
            current_chunk = ""

        # If the paragraph itself fits within the limit,
        # start a new chunk with the complete paragraph.
        if len(paragraph) <= chunk_size:
            current_chunk = paragraph
            continue

        # If the paragraph is too large, split it further.
        start = 0

        while start < len(paragraph):
            end = start + chunk_size

            chunk = paragraph[start:end].strip()

            if chunk:
                chunks.append(chunk)

            start = end - chunk_overlap

    # Add the final pending chunk.
    if current_chunk:
        chunks.append(current_chunk)

    return chunks