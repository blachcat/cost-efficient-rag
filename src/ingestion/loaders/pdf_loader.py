"""
PDF document loader.
"""
from datetime import UTC, datetime
from pathlib import Path

from pypdf import PdfReader

from src.ingestion.cleaner import TextCleaner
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

        reader = PdfReader(file_path)

        text = []

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text.append(page_text)

        content = TextCleaner.clean("\n".join(text))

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