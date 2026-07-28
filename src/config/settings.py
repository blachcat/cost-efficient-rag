"""
Application configuration.

Loads configuration from environment variables.
"""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application

    app_name: str = Field(default="Cost-Efficient-RAG")
    app_version: str = Field(default="1.0.0")
    environment: str = Field(default="development")
    debug: bool = Field(default=True)

    # API

    api_host: str = Field(default="127.0.0.1")
    api_port: int = Field(default=8000)

    # OpenAI

    openai_api_key: str = Field(default="")
    openai_chat_model: str = Field(default="gpt-4o-mini")

    # Embeddings

    embedding_model: str = Field(
        default="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Vector Store

    vector_db_path: str = Field(default="./data/lancedb")
    vector_table_name: str = Field(default="document_chunks")

    # Chunking

    chunk_size: int = Field(default=500)

    chunk_overlap: int = Field(default=50)

    # Retrieval

    top_k: int = Field(default=5)
    
    lancedb_uri: str

    similarity_threshold: float = Field(default=0.35)

    # Logging

    log_level: str = Field(default="INFO")

    log_dir: str = Field(default="./logs")
    
    gemini_api_key: str
    gemini_model: str = "gemini-2.5-flash"


@lru_cache
def get_settings() -> Settings:
    """
    Returns a singleton Settings instance.
    """
    return Settings()


settings = get_settings()