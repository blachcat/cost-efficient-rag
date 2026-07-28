import time

from src.llm.generator import Generator
from src.logging import logger
from src.retrieval import Retriever

from .prompt_builder import PromptBuilder
from .response import RAGResponse


class RAGPipeline:

    def __init__(self):

        self.retriever = Retriever()
        self.generator = Generator()

    def answer(
        self,
            question: str,
        ) -> RAGResponse:

        retrieval_start = time.perf_counter()

        results = self.retriever.retrieve(question)

        retrieval_time_ms = (
            time.perf_counter() - retrieval_start
        ) * 1000

        if not results:
            
            logger.warning(
                f"No relevant chunks found for question: {question}"
            )

            return RAGResponse(
            question=question,
            answer="I couldn't find any relevant information.",
            retrieved_chunks=[],
            retrieval_time_ms=retrieval_time_ms,
            generation_time_ms=0.0,
            total_time_ms=retrieval_time_ms,
            model=self.generator.client.model,
        )

        prompt = PromptBuilder.build(
            question,
            results,
        )

        generation_start = time.perf_counter()

        answer = self.generator.generate(prompt)

        generation_time_ms = (
            time.perf_counter() - generation_start
        ) * 1000

        total_time_ms = (
            retrieval_time_ms +
            generation_time_ms
        )

        logger.info(
            "RAG Request\n"
            f"Question: {question}\n"
            f"Retrieved Chunks: {len(results)}\n"
            f"Retrieval Time: {retrieval_time_ms:.2f} ms\n"
            f"Generation Time: {generation_time_ms:.2f} ms\n"
            f"Total Time: {total_time_ms:.2f} ms\n"
            f"Model: {self.generator.model}"
        )

        return RAGResponse(
            question=question,
            answer=answer,
            retrieved_chunks=results,
            retrieval_time_ms=retrieval_time_ms,
            generation_time_ms=generation_time_ms,
            total_time_ms=total_time_ms,
            model=self.generator.model,
        )