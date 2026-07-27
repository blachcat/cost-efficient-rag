from pathlib import Path

from src.config import settings
from src.embeddings import EmbeddingService
from src.ingestion.chunker import DocumentChunker
from src.ingestion.loaders import LoaderFactory


def main():

    path = Path("data/raw_documents/sample.pdf")

    loader = LoaderFactory.get_loader(path)

    document = loader.load(path)

    chunker = DocumentChunker()

    chunks = chunker.split(document)

    embedding_service = EmbeddingService(
        settings.embedding_model
    )

    embedding = embedding_service.embed_text(
        chunks[0].text
    )

    print(f"Embedding Dimension : {len(embedding)}")

    print()

    print(embedding[:10])


if __name__ == "__main__":
    main()