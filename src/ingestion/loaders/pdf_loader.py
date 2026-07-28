"""
PDF document loader.
"""
from datetime import UTC, datetime
from pathlib import Path


import fitz  # PyMuPDF

from src.ingestion.cleaner import DocumentCleaner
from src.models import DocumentMetadata, RawDocument

from .base import BaseDocumentLoader


class PDFLoader(BaseDocumentLoader):
    """
    Loads PDF documents into RawDocument objects.
    """

    def load(self, file_path: Path) -> RawDocument:

        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if file_path.suffix.lower() != ".pdf":
            raise ValueError(f"Expected a PDF file, got: {file_path.suffix}")

        document = fitz.open(file_path)

        pages = []

        for page in document:
            page_text = page.get_text("text")

            if page_text:
                pages.append(page_text)

        document.close()

        content = DocumentCleaner.clean(
            "\n".join(pages)
        )

        metadata = DocumentMetadata(
            source=str(file_path),
            file_name=file_path.name,
            file_type="pdf",
            file_size=file_path.stat().st_size,
            last_modified=datetime.fromtimestamp(
                file_path.stat().st_mtime,
                UTC,
            ),
        )

        return RawDocument(
            content=content,
            metadata=metadata,
        )