from pydantic import BaseModel


class QueryRequest(BaseModel):
    question: str


class CitationResponse(BaseModel):
    source: str
    chunk: int


class QueryResponse(BaseModel):
    question: str
    answer: str
    citations: list[CitationResponse]