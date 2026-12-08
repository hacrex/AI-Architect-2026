# Day 01 — Foundations for AI Architecture

## Enterprise AI Knowledge Assistant

A RAG-based knowledge assistant demonstrating AI architecture foundations: model gateway, observability, auth, and RAG pipeline.

## Architecture

```
Client → API Gateway → RAG Pipeline → Model Gateway → LLM Provider
                              ↑              ↑
                          Auth Layer   Observability
```

## Components

| Component | Purpose |
|-----------|---------|
| `app/main.py` | FastAPI application with `/health`, `/query`, `/query/stream`, `/ingest`, `/metrics` |
| `app/rag.py` | RAG pipeline with ChromaDB vector store, retrieval, context building, ingestion |
| `app/model_gateway.py` | Async model gateway with OpenAI provider fallback and cost tracking |
| `app/auth.py` | Bearer token authentication with role-based permissions |
| `app/observability.py` | Metrics collector for request latency, success/failure rates |
| `app/models.py` | Pydantic models for request/response validation |
| `config/settings.py` | Pydantic-settings based configuration with env var validation |

## Quick Start

```bash
cd 01-foundations/sample-app

# Install dependencies
pip install -r requirements.txt

# Copy and configure environment
cp config/.env.example config/.env
# Edit config/.env with your OPENAI_API_KEY

# Run the app
python app/main.py

# Or with Docker
docker-compose up -d
```

## API Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/health` | Health check with component status | No |
| POST | `/api/v1/query` | Query the knowledge base | Yes |
| POST | `/api/v1/query/stream` | Streaming query response | Yes |
| POST | `/api/v1/ingest` | Ingest a document (admin only) | Yes (admin) |
| GET | `/api/v1/metrics` | Observability metrics | Yes (admin) |

## Testing

```bash
pytest -v
```

## Docker

```bash
docker build -t ai-knowledge-assistant -f docker/Dockerfile .
docker-compose up -d
```

## Kubernetes

```bash
kubectl apply -f k8s/
```

## Environment Variables

See `config/.env.example` for all required and optional variables.
