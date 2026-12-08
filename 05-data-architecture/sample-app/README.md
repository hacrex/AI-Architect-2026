# Day 05 — Data Architecture

## RAG Pipeline with Permissions

A data pipeline for document ingestion, chunking, embedding, and permission-aware retrieval.

## Components

| Component | Purpose |
|-----------|---------|
| `app/main.py` | FastAPI app with ingestion and query endpoints |
| `app/ingestion.py` | Document ingestion pipeline |
| `app/chunker.py` | Fixed, semantic, and structure-aware chunking strategies |
| `app/embeddings.py` | Embedding provider abstraction |
| `app/vectordb.py` | In-memory vector store with metadata filtering |
| `app/retrieval.py` | Permission-aware retrieval engine |
| `app/auth.py` | Authentication and permission checking |
| `app/metadata.py` | Document metadata store |
| `app/models.py` | Pydantic models |
| `config/settings.py` | Chunking, embedding, and database configuration |

## Quick Start

```bash
cd 05-data-architecture/sample-app
pip install -r requirements.txt
cp config/.env.example config/.env
python app/main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| POST | `/ingest` | Ingest a document |
| POST | `/query` | Query with permission-aware retrieval |
| POST | `/compare-chunking` | Compare chunking strategies |

## Testing

```bash
pytest -v
```

## Docker & Kubernetes

```bash
docker build -t data-pipeline -f docker/Dockerfile .
docker-compose up -d
kubectl apply -f k8s/
```
