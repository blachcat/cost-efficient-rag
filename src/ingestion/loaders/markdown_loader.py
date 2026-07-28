"""
Markdown document loader.
"""

from datetime import UTC, datetime
from pathlib import Path

import markdown
from bs4 import BeautifulSoup

from src.ingestion.cleaner import DocumentCleaner
from src.models import DocumentMetadata, RawDocument

from .base import BaseDocumentLoader


class MarkdownLoader(BaseDocumentLoader):
    """
    Loads Markdown documents into RawDocument objects.
    """

    def load(self, file_path: Path) -> RawDocument:

        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if file_path.suffix.lower() not in {".md", ".markdown"}:
            raise ValueError(f"Expected a Markdown file, got: {file_path.suffix}")

        md = file_path.read_text(encoding="utf-8")

        html = markdown.markdown(md)

        soup = BeautifulSoup(html, "html.parser")

        content = DocumentCleaner.clean(
            soup.get_text(separator="\n", strip=True)
        )

        metadata = DocumentMetadata(
            source=str(file_path),
            file_name=file_path.name,
            file_type="md",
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