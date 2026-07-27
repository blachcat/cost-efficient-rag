"""
Abstract base class for all document loaders.
"""

from abc import ABC, abstractmethod
from pathlib import Path

from src.models import RawDocument


class BaseDocumentLoader(ABC):
    """
    Base interface for all document loaders.

    Every loader must implement the `load` method and return a RawDocument.
    """

    @abstractmethod
    def load(self, file_path: Path) -> RawDocument:
        """
        Load a document from disk.

        Args:
            file_path: Path to the document.

        Returns:
            RawDocument
        """
        raise NotImplementedError