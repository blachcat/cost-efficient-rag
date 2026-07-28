from dataclasses import dataclass

from src.retrieval import SearchResult

from .citation import Citation


@dataclass
class RAGResponse:
    question: str
    answer: str
    retrieved_chunks: list[SearchResult]

    retrieval_time_ms: float
    generation_time_ms: float
    total_time_ms: float

    model: str

    @property
    def citations(self) -> list[Citation]:

        seen = set()
        citations = []

        for chunk in self.retrieved_chunks:

            key = (chunk.source, chunk.chunk_index)

            if key in seen:
                continue

            seen.add(key)

            citations.append(
                Citation(
                    source=chunk.source,
                    chunk_index=chunk.chunk_index,
                )
            )

        return citations