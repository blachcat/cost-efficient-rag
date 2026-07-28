# Cost Analysis

## Objective

This project is designed to minimize operational cost while maintaining accurate Retrieval-Augmented Generation (RAG) performance.

The primary cost-saving strategies are:

- Local document storage using LanceDB
- Free local embedding generation using Sentence Transformers
- Retrieval before generation to reduce prompt size
- Cost-efficient Gemini Flash model for answer generation

## Cost-Efficient Design Choices

### Vector Database

- **LanceDB**
- Runs locally
- No hosting cost
- No API charges
- Fast vector similarity search

### Embedding Model

- **all-MiniLM-L6-v2**
- Runs locally using Sentence Transformers
- No embedding API cost
- 384-dimensional embeddings
- Good balance between speed and retrieval quality

### Large Language Model

- **Gemini 3.5 Flash**
- Used only after retrieving relevant chunks
- Reduces unnecessary token usage
- Lower cost compared to larger reasoning models

## Performance Summary

Evaluation Results

| Metric | Observation |
|--------|-------------|
| Retrieval Latency | ~100–170 ms |
| Generation Latency | ~9–27 seconds |
| Evaluation Accuracy | 4/4 test cases answered correctly |

## Cost Optimization Strategy

The application minimizes operational cost using the following workflow:

1. Documents are embedded once during ingestion and stored locally in LanceDB.
2. User queries are converted into embeddings using a local embedding model.
3. Only the most relevant document chunks are retrieved.
4. Only those retrieved chunks are sent to the language model.
5. This reduces the number of input tokens processed by the LLM, lowering inference cost while maintaining answer quality.

## Current Limitations

- The current implementation does not record prompt and completion token usage from the Gemini API.
- Cost estimation is therefore based on architectural decisions and published model pricing rather than measured token counts.
- Generation latency depends on external API response time and network conditions.

## Future Improvements

Possible enhancements include:

- Record prompt and completion token counts for every request.
- Calculate the estimated cost per query using model pricing.
- Cache responses for frequently asked questions.
- Support streaming responses to improve perceived latency.
- Evaluate smaller or quantized language models for local deployment.