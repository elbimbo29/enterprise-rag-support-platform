"""
============================================================
Document Loader

Purpose:
    Loads document content from the application's knowledge
    base.

Responsibilities:
    - Accept a document file path.
    - Validate that the document exists.
    - Read the document using UTF-8 encoding.
    - Return the document content as text.

Architecture Position:

    Document File
         │
         ▼
    Document Loader
         │
         ▼
      Raw Text
         │
         ▼
       Chunker

Design Principle:
    The document loader is responsible only for reading
    documents. It does not perform chunking, embedding,
    retrieval, or LLM generation.

Sprint:
    Sprint 3 – Retrieval-Augmented Generation
============================================================
"""

import logging
from pathlib import Path


logger = logging.getLogger(__name__)


def load_document(file_path: str | Path) -> str:
    """
    Load a text document from disk.

    Args:
        file_path:
            Path to the document. Accepts either a string
            or pathlib.Path object.

    Returns:
        The document contents as a string.

    Raises:
        FileNotFoundError:
            If the specified document does not exist.

        ValueError:
            If the provided path does not point to a file.
    """

    path = Path(file_path)

    logger.info(
        "Loading document: %s",
        path,
    )

    if not path.exists():
        raise FileNotFoundError(
            f"Document not found: {path}"
        )

    if not path.is_file():
        raise ValueError(
            f"Document path is not a file: {path}"
        )

    content = path.read_text(
        encoding="utf-8",
    )

    logger.info(
        "Document loaded successfully: %s (%d characters)",
        path,
        len(content),
    )

    return content