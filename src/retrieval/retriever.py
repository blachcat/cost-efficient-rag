from src.config import settings
from src.embeddings import EmbeddingService
from src.vectorstore import LanceDBStore

from .search_result import SearchResult


class Retriever:

    def __init__(self):

        self.embedding_service = EmbeddingService(
            settings.embedding_model
        )

        self.store = LanceDBStore()

        self.table = self.store.get_table("documents")

    def retrieve(
        self,
        query: str,
        top_k: int | None = None,
    ) -> list[SearchResult]:

        if top_k is None:
            top_k = settings.top_k

        query_vector = self.embedding_service.embed_text(query)

        rows = self.store.search(
            self.table,
            query_vector,
            top_k,
        )

        results = []

        for row in rows:

            results.append(
                SearchResult(
                    chunk_id=row["chunk_id"],
                    document_id=row["document_id"],
                    text=row["text"],
                    score=row["_distance"],
                    source=row["source"],
                    chunk_index=row["chunk_index"],
                )
            )

        return results