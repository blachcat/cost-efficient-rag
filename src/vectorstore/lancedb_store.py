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

    def insert(self, table, rows: list[dict]):
        table.add(rows)