"""
Text normalization utilities.

This module cleans extracted text while preserving its meaning.
"""

import re


class TextCleaner:
    """
    Utility class for text normalization.
    """

    @staticmethod
    def clean(text: str) -> str:
        """
        Clean extracted document text.

        Args:
            text: Raw extracted text.

        Returns:
            Cleaned text.
        """

        if not text:
            return ""

        # Normalize line endings
        text = text.replace("\r\n", "\n").replace("\r", "\n")

        # Replace tabs with spaces
        text = text.replace("\t", " ")

        # Remove trailing spaces
        text = re.sub(r"[ \t]+$", "", text, flags=re.MULTILINE)

        # Collapse multiple spaces
        text = re.sub(r"[ ]{2,}", " ", text)

        # Collapse 3+ blank lines into 2
        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()