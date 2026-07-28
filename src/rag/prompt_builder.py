from src.llm.prompts import RAG_SYSTEM_PROMPT
from src.retrieval import SearchResult


class PromptBuilder:
    """
    Builds grounded prompts for the LLM.
    """

    @staticmethod
    def build(
        question: str,
        chunks: list[SearchResult],
    ) -> str:

        context = []

        for chunk in chunks:

            context.append(
                f"""
Source Chunk {chunk.chunk_index}

{chunk.text}
"""
            )

        context = "\n\n".join(context)

        return f"""
{RAG_SYSTEM_PROMPT}

Context
=======

{context}

Question
========

{question}

Answer
======
"""