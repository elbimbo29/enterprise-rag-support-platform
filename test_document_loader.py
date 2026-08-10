from pathlib import Path
from app.rag.document_loader import load_document

document_path = Path("data/documents/refund-policy.txt")
content = load_document(document_path)
print(content)
print("\nDOCUMENT LOADED SUCCESSFULLY\n")
