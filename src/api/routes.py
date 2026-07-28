from fastapi import APIRouter

from src.rag import RAGPipeline

from .schemas import (
    CitationResponse,
    QueryRequest,
    QueryResponse,
)

router = APIRouter()

pipeline = RAGPipeline()


@router.post(
    "/query",
    response_model=QueryResponse,
)
def query(request: QueryRequest):

    response = pipeline.answer(request.question)

    return QueryResponse(
        question=response.question,
        answer=response.answer,
        citations=[
            CitationResponse(
                source=c.source,
                chunk=c.chunk_index,
            )
            for c in response.citations[:3]
        ],
    )