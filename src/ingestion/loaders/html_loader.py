"""
HTML document loader.
"""

from datetime import UTC, datetime
from pathlib import Path

from bs4 import BeautifulSoup

from src.ingestion.cleaner import DocumentCleaner
from src.models import DocumentMetadata, RawDocument

from .base import BaseDocumentLoader


class HTMLLoader(BaseDocumentLoader):
    """
    Loads HTML documents into RawDocument objects.
    """

    def load(self, file_path: Path) -> RawDocument:

        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if file_path.suffix.lower() not in {".html", ".htm"}:
            raise ValueError(f"Expected an HTML file, got: {file_path.suffix}")

        html = file_path.read_text(encoding="utf-8")

        soup = BeautifulSoup(html, "html.parser")

        # Remove unwanted elements
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        content = DocumentCleaner.clean(
            soup.get_text(separator="\n", strip=True)
        )

        metadata = DocumentMetadata(
            source=str(file_path),
            file_name=file_path.name,
            file_type="html",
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