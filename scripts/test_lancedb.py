from src.retrieval import Retriever


def main():

    retriever = Retriever()

    results = retriever.retrieve(
        "What programming languages does Rahul know?"
    )

    print(f"Retrieved {len(results)} chunks\n")

    for result in results:

        print("=" * 80)

        print(f"Score : {result.score:.4f}")

        print(f"Chunk : {result.chunk_index}")

        print()

        print(result.text[:300])

        print()


if __name__ == "__main__":
    main()