from pathlib import Path

from src.config import settings
from src.embeddings import EmbeddingService
from src.ingestion.chunker import DocumentChunker
from src.ingestion.loaders import LoaderFactory
from src.vectorstore import LanceDBStore


TABLE_NAME = "documents"


def main():

    loader = LoaderFactory.get_loader(
        Path("data/raw_documents/sample.pdf")
    )

    document = loader.load(
        Path("data/raw_documents/sample.pdf")
    )

    chunker = DocumentChunker()

    chunks = chunker.split(document)

    embedding_service = EmbeddingService(
        settings.embedding_model
    )

    store = LanceDBStore()

    table = store.get_table(TABLE_NAME)

    records = []

    for chunk in chunks:

        vector = embedding_service.embed_text(
            chunk.text
        )

        records.append(
            {
                "chunk_id": chunk.chunk_id,
                "document_id": chunk.document_id,
                "text": chunk.text,
                "vector": vector,
                "source": chunk.metadata.source,
                "chunk_index": chunk.metadata.chunk_index,
                "file_name": document.metadata.file_name,
                "file_type": document.metadata.file_type,
            }
        )

    inserted = store.insert(
    table,
    records,
)

    print(f"Inserted {inserted} new chunks.")


if __name__ == "__main__":
    main()