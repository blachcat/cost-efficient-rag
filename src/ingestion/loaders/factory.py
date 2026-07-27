"""
Factory for selecting the appropriate document loader.
"""

from pathlib import Path

from .base import BaseDocumentLoader
from .html_loader import HTMLLoader
from .markdown_loader import MarkdownLoader
from .pdf_loader import PDFLoader


class LoaderFactory:
    """
    Returns the correct loader based on file extension.
    """

    _LOADERS = {
        ".pdf": PDFLoader,
        ".html": HTMLLoader,
        ".htm": HTMLLoader,
        ".md": MarkdownLoader,
        ".markdown": MarkdownLoader,
    }

    @classmethod
    def get_loader(cls, file_path: Path) -> BaseDocumentLoader:
        extension = file_path.suffix.lower()

        loader = cls._LOADERS.get(extension)

        if loader is None:
            raise ValueError(f"Unsupported file type: {extension}")

        return loader()