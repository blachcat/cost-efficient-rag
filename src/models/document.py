"""
Document models used throughout the RAG pipeline.
"""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class DocumentMetadata(BaseModel):
    """
    Metadata describing the source document.
    """

    model_config = ConfigDict(extra="forbid")

    source: str = Field(..., description="Original file path or document name")

    file_name: str = Field(..., description="Name of the source file")

    file_type: str = Field(..., description="pdf, html or md")

    file_size: int = Field(..., ge=0, description="File size in bytes")

    last_modified: datetime = Field(
        ..., description="Last modified timestamp"
    )


class RawDocument(BaseModel):
    """
    Represents a loaded document before chunking.
    """

    model_config = ConfigDict(extra="forbid")

    content: str

    metadata: DocumentMetadata


class ChunkMetadata(BaseModel):
    """
    Metadata associated with an individual chunk.
    """

    model_config = ConfigDict(extra="forbid")

    chunk_index: int

    start_char: int

    end_char: int

    source: str

    page_number: int | None = None

    extra_metadata: dict[str, Any] = Field(default_factory=dict)


class DocumentChunk(BaseModel):
    """
    Represents a chunk ready for embedding.
    """

    model_config = ConfigDict(extra="forbid")

    chunk_id: str

    document_id: str

    text: str

    embedding: list[float] | None = None

    metadata: ChunkMetadata