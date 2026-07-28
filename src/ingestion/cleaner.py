import re


class DocumentCleaner:
    """
    Cleans extracted document text.
    """

    @staticmethod
    def clean(text: str) -> str:
        if not text:
            return ""

        # Normalize line endings
        text = text.replace("\r\n", "\n")
        text = text.replace("\r", "\n")

        # Remove common PDF artifacts
        text = re.sub(r"[^\x09\x0A\x0D\x20-\x7E]", " ", text)

        # Remove multiple spaces
        text = re.sub(r"[ \t]+", " ", text)

        # Remove excessive blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()