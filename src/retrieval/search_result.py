from dataclasses import dataclass


@dataclass
class SearchResult:

    chunk_id: str

    document_id: str

    text: str

    score: float

    source: str

    chunk_index: int