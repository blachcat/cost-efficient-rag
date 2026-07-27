from pathlib import Path

from src.ingestion.loaders.pdf_loader import PDFLoader
from src.logging import logger


def main() -> None:

    loader = PDFLoader()

    document = loader.load(
        Path("data/raw_documents/sample.pdf")
    )

    logger.success("PDF loaded successfully!")

    logger.info(f"Characters : {len(document.content)}")

    logger.info(document.content[:1000])


if __name__ == "__main__":
    main()