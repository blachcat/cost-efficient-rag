from pathlib import Path

import lancedb
import pyarrow as pa

from src.config import settings


class LanceDBStore:
    def __init__(self):
        self.db = lancedb.connect(settings.lancedb_uri)

        self.schema = pa.schema(
            [
                pa.field("chunk_id", pa.string()),
                pa.field("document_id", pa.string()),
                pa.field("text", pa.string()),
                pa.field("vector", pa.list_(pa.float32(), 384)),
                pa.field("source", pa.string()),
                pa.field("chunk_index", pa.int32()),
                pa.field("file_name", pa.string()),
                pa.field("file_type", pa.string()),
            ]
        )

    def get_table(self, table_name: str):

        if table_name in self.db.table_names():
            return self.db.open_table(table_name)

        return self.db.create_table(
            table_name,
            schema=self.schema,
        )

    def insert(self, table, rows: list[dict]) -> int:
        """
        Insert only new chunks.
        Returns number of inserted rows.
        """

        existing_ids = self.get_existing_chunk_ids(table)

        new_rows = [
            row
            for row in rows
            if row["chunk_id"] not in existing_ids
        ]

        if new_rows:
            table.add(new_rows)

        return len(new_rows)
    
    def get_existing_chunk_ids(self, table) -> set[str]:
        """
        Return all existing chunk IDs.
        """

        data = table.to_pandas()

        if data.empty:
            return set()

        return set(data["chunk_id"].tolist())
    
    def search(
    self,
    table,
    query_vector: list[float],
    top_k: int,
):
        """
        Perform vector similarity search.
        """

        return (
            table.search(query_vector)
            .limit(top_k)
            .to_list()
        )