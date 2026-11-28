# AI Recruitment Data Platform

A portfolio project demonstrating AI-ready recruitment data pipelines: structured resume enrichment, embeddings, semantic candidate search, RAG-style matching, batch processing, and evaluation.

## Features

- Structured extraction from resume text using Pydantic schemas
- Heuristic or LLM-ready enrichment service
- Sentence-transformer embeddings
- PostgreSQL `pgvector` storage
- FastAPI candidate search API
- Apache Airflow-style batch pipeline example
- Retrieval and extraction evaluation metrics
- Docker Compose local environment

## Architecture

```text
Resume/Job Text
      |
      v
FastAPI / Batch Pipeline
      |
      v
Text Normalization + Extraction
      |
      v
Embeddings + Structured Metadata
      |
      v
PostgreSQL / pgvector
      |
      v
Hybrid or Semantic Search -> Ranked Matches
```

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/load_demo_data.py
uvicorn app.main:app --reload
```

Open `http://localhost:8000/docs`.

## API Endpoints

- `POST /candidates/search` — semantic candidate search
- `POST /candidates/enrich` — validate and enrich candidate text
- `GET /health` — application health check

## Example Search

```bash
curl -X POST http://localhost:8000/candidates/search \
  -H 'Content-Type: application/json' \
  -d '{"query":"Python data engineer with Spark and AWS","limit":5}'
```

## Project Structure

```text
app/
  main.py
  models.py
  extraction.py
  embeddings.py
  services.py
pipelines/
  candidate_enrichment.py
scripts/
  load_demo_data.py
tests/
  test_extraction.py
  test_api.py
data/
  candidates.json
```

## Development

```bash
pytest
ruff check .
```

## Production Considerations

- Replace the demo in-memory store with PostgreSQL and pgvector.
- Use managed embeddings or a self-hosted model endpoint.
- Add an LLM provider adapter for structured extraction.
- Add schema validation, retries, and dead-letter storage.
- Schedule enrichment jobs with Airflow or Dagster.
- Evaluate retrieval using labeled relevance queries.
- Redact PII and apply retention and access controls.

## License

MIT
