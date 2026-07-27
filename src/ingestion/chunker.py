"""
Document chunking.
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.utils.id_generator import IDGenerator

from src.config import settings
from src.models import (
    ChunkMetadata,
    DocumentChunk,
    RawDocument,
)


class DocumentChunker:
    """
    Splits RawDocument into DocumentChunks.
    """

    def __init__(self):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                "",
            ],
        )

    def split(self, document: RawDocument):

        chunks = self.splitter.split_text(
            document.content
        )
        
        document_id = IDGenerator.generate_document_id(
    document.content
)

        result = []

        for index, chunk in enumerate(chunks):

            result.append(
                DocumentChunk(
                    document_id=document_id,

                    chunk_id=IDGenerator.generate_chunk_id(
                        document_id=document_id,
                        chunk_index=index,
                        chunk_text=chunk,
                    ),
                    text=chunk,
                    metadata=ChunkMetadata(
                        chunk_index=index,
                        start_char=0,
                        end_char=0,
                        source=document.metadata.source,
                    ),
                )
            )

        return result