# Cost-Efficient Retrieval-Augmented Generation (RAG) Application

A production-oriented Retrieval-Augmented Generation (RAG) application built with FastAPI, LanceDB, Sentence Transformers, and Google Gemini.

The application ingests documents, stores vector embeddings locally, retrieves the most relevant context for a user query, and generates grounded responses using a Large Language Model (LLM).

The project emphasizes:

- Cost-efficient architecture
- Modular and maintainable code
- Local vector storage
- Fast semantic retrieval
- API-first design
- Evaluation and performance measurement

## Features

- Document ingestion for PDF, HTML, and Markdown files
- Automatic document cleaning and chunking
- Local embedding generation using Sentence Transformers
- Local vector database using LanceDB
- Semantic similarity search
- Google Gemini integration for answer generation
- FastAPI REST API
- Structured logging with Loguru
- Evaluation pipeline with latency measurements
- Source citations for retrieved document chunks

## Technology Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.11 |
| API | FastAPI |
| Vector Database | LanceDB |
| Embedding Model | all-MiniLM-L6-v2 |
| LLM | Google Gemini 3.5 Flash |
| Document Parsing | PyMuPDF, BeautifulSoup4, Markdown |
| Logging | Loguru |
| Evaluation | Custom evaluation pipeline |

## Project Structure

```text
cost-efficient-rag/
├── data/                  # Source documents and LanceDB storage
├── docs/                  # Project documentation
├── logs/                  # Application logs
├── results/               # Evaluation results
├── scripts/               # Utility and evaluation scripts
├── src/
│   ├── api/               # FastAPI application
│   ├── config/            # Configuration and settings
│   ├── embeddings/        # Embedding generation
│   ├── ingestion/         # Document ingestion pipeline
│   ├── llm/               # Gemini client and generator
│   ├── logging/           # Loguru configuration
│   ├── models/            # Data models
│   ├── rag/               # RAG pipeline
│   ├── retrieval/         # Vector retrieval
│   ├── utils/             # Utility functions
│   └── vectorstore/       # LanceDB integration
├── tests/                 # Reserved for future automated tests
├── requirements.txt
└── README.md
```

## Architecture

The application follows a modular Retrieval-Augmented Generation (RAG) workflow:

```text
                +----------------------+
                |   Source Documents   |
                | PDF / HTML / MD      |
                +----------+-----------+
                           |
                           v
                +----------------------+
                | Document Ingestion   |
                | Cleaning & Chunking  |
                +----------+-----------+
                           |
                           v
                +----------------------+
                | Embedding Generation |
                | all-MiniLM-L6-v2     |
                +----------+-----------+
                           |
                           v
                +----------------------+
                | LanceDB Vector Store |
                +----------+-----------+
                           |
             User Query    |
                  |        |
                  v        |
          +----------------------+
          | Semantic Retrieval   |
          +----------+-----------+
                     |
                     v
          +----------------------+
          | Prompt Builder       |
          +----------+-----------+
                     |
                     v
          +----------------------+
          | Gemini 3.5 Flash LLM |
          +----------+-----------+
                     |
                     v
          +----------------------+
          | Grounded Response    |
          | + Source Citations   |
          +----------------------+
```

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd cost-efficient-rag
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root and add your Google Gemini API key.

```env
GOOGLE_API_KEY=your_api_key_here
```

The application uses environment variables for configuration through Pydantic Settings.

## Running the Application

### Ingest Documents

```bash
python -m scripts.ingest_documents
```

### Test the RAG Pipeline

```bash
python -m scripts.test_rag
```

### Run the Evaluation

```bash
python -m scripts.run_evaluation
```

### Start the API

```bash
uvicorn src.api.app:app --reload
```

After starting the server:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

## API Usage

### Health Check

**GET**

```text
/health
```

Example response:

```json
{
  "status": "healthy"
}
```

---

### Query Endpoint

**POST**

```text
/query
```

Example request:

```json
{
  "question": "What programming languages does Rahul know?"
}
```

Example response:

```json
{
  "question": "What programming languages does Rahul know?",
  "answer": "...",
  "retrieved_chunks": [...],
  "retrieval_time_ms": 118.0,
  "generation_time_ms": 7200.0,
  "total_time_ms": 7318.0,
  "model": "gemini-3.5-flash"
}
```

## Evaluation

The project includes an evaluation script to measure response quality and performance.

Run:

```bash
python -m scripts.run_evaluation
```

The evaluation records:

- Retrieved document chunks
- Retrieval latency
- Generation latency
- Total response latency
- Generated answers

Results are saved to:

```text
results/evaluation.json
```

## Cost-Efficient Design

The application is designed to minimize operational costs while maintaining response quality.

Key optimizations include:

- Local embedding generation
- Local LanceDB vector storage
- Retrieval before generation to reduce token usage
- Lightweight embedding model (`all-MiniLM-L6-v2`)
- Google Gemini 3.5 Flash for low-cost inference
- Modular architecture to simplify maintenance and future upgrades

A detailed discussion is available in:

```text
docs/cost_analysis.md
```

## Future Improvements

Potential enhancements include:

- Hybrid (keyword + semantic) retrieval
- Retrieval re-ranking
- Streaming responses
- Automated evaluation with benchmark datasets
- Docker support
- CI/CD pipeline
- User authentication and rate limiting
- Multi-document collections

## License

This project was developed as part of an AI/ML engineering take-home assignment and is intended for educational and evaluation purposes.