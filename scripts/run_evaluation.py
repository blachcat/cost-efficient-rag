import json
from pathlib import Path

from src.rag import RAGPipeline

TEST_CASES = [
    {
        "question": "What programming languages does Rahul know?",
        "expected": "C++, Python, JavaScript, SQL, HTML, CSS",
    },
    {
        "question": "What is Rahul's CGPA?",
        "expected": "8.85",
    },
    {
        "question": "Which cloud platform has Rahul used?",
        "expected": "AWS",
    },
    {
        "question": "Name one cybersecurity project.",
        "expected": "Website Vulnerability Scanner",
    },
]

pipeline = RAGPipeline()

def main():

    results = []

    for test_case in TEST_CASES:

        question = test_case["question"]
        expected = test_case["expected"]

        print(f"Evaluating: {question}")

        response = pipeline.answer(question)
        results.append(
            {
                "question": question,
                "expected": expected,
                "answer": response.answer,
                "retrieval_time_ms": response.retrieval_time_ms,
                "generation_time_ms": response.generation_time_ms,
                "total_time_ms": response.total_time_ms,
                "model": response.model,
                "citations": [
                    {
                        "source": citation.source,
                        "chunk": citation.chunk_index,
                    }
                    for citation in response.citations
                ],
                "is_match": expected.lower() in response.answer.lower(),
            }
        )
        output_dir = Path("results")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "evaluation.json"

    with open(
        output_file,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False,
        )
    print()

    print("=" * 60)

    print("Evaluation Complete")

    print(f"Questions Evaluated : {len(results)}")

    average_latency = (
        sum(result["total_time_ms"] for result in results)
        / len(results)
    )

    print(f"Average Latency : {average_latency:.2f} ms")

    print(f"Results Saved To : {output_file}")
    
if __name__ == "__main__":
    main()