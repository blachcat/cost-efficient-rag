"""
Utility functions for deterministic document and chunk IDs.
"""

import hashlib


class IDGenerator:
    """
    Generates deterministic SHA256 IDs.
    """

    @staticmethod
    def generate_document_id(text: str) -> str:
        return hashlib.sha256(
            text.encode("utf-8")
        ).hexdigest()

    @staticmethod
    def generate_chunk_id(
        document_id: str,
        chunk_index: int,
        chunk_text: str,
    ) -> str:

        value = (
            f"{document_id}"
            f"{chunk_index}"
            f"{chunk_text}"
        )

        return hashlib.sha256(
            value.encode("utf-8")
        ).hexdigest()