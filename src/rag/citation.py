from dataclasses import dataclass


@dataclass(frozen=True)
class Citation:
    source: str
    chunk_index: int