from src.rag import RAGPipeline


def main():

    rag = RAGPipeline()

    question = "What programming languages does Rahul know?"

    response = rag.answer(question)

    print("\nQuestion:")
    print(response.question)

    print("\nAnswer:")
    print(response.answer)

    print("\nSources:")

    for citation in response.citations:
        print(
            f"- {citation.source} "
            f"(Chunk {citation.chunk_index})"
        )

    print("\nPerformance")

    print(
        f"Retrieval Time : "
        f"{response.retrieval_time_ms:.2f} ms"
    )

    print(
        f"Generation Time: "
        f"{response.generation_time_ms:.2f} ms"
    )

    print(
        f"Total Time     : "
        f"{response.total_time_ms:.2f} ms"
    )

    print(
        f"Model          : "
        f"{response.model}"
    )


if __name__ == "__main__":
    main()