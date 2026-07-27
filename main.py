from pathlib import Path

from src.ingestion.chunker import DocumentChunker
from src.ingestion.loaders import LoaderFactory
from src.logging import logger


def main():

    path = Path("data/raw_documents/sample.pdf")

    loader = LoaderFactory.get_loader(path)

    document = loader.load(path)

    chunker = DocumentChunker()

    chunks = chunker.split(document)

    logger.success(f"Chunks : {len(chunks)}")

    for chunk in chunks[:2]:

        logger.info(f"Document ID : {chunk.document_id}")

        logger.info(f"Chunk ID : {chunk.chunk_id}")

        logger.info(f"Chunk Index : {chunk.metadata.chunk_index}")

        logger.info("-" * 80)


if __name__ == "__main__":
    main()