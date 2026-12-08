# Day 07 — AI System Architecture

## Full AI System Architecture

A complete AI system with gateway, RAG, agents, model routing, context assembly, observability, and security.

## Components

| Component | Purpose |
|-----------|---------|
| `app/main.py` | FastAPI app with full system endpoints |
| `app/gateway.py` | AI Gateway with rate limiting and security context |
| `app/rag.py` | RAG service with retrieval and ingestion |
| `app/agents.py` | Agent service with tool execution |
| `app/model_router.py` | Model selection and cost estimation |
| `app/context.py` | Context assembly from RAG + agent results |
| `app/observability.py` | Observability service with traces and cost tracking |
| `app/security.py` | Security service with auth, audit, and budget enforcement |
| `app/models.py` | Pydantic models |
| `config/settings.py` | Gateway, RAG, model router, agent, security configuration |
| `pipelines/adr_manager.py` | ADR management pipeline |
| `pipelines/request_pipeline.py` | Request processing pipeline |

## Quick Start

```bash
cd 07-system-architecture/sample-app
pip install -r requirements.txt
cp config/.env.example config/.env
python app/main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check with all component status |
| POST | `/auth/login` | Authenticate user |
| POST | `/ai/query` | Full AI query pipeline |
| GET | `/rag/stats` | RAG statistics |
| POST | `/rag/ingest` | Ingest document to RAG |
| GET | `/agents/tools` | List available agent tools |
| GET | `/models/routes` | List model routes |
| GET | `/observability/dashboard` | Observability dashboard |
| GET | `/security/audit` | Audit log |

## Testing

```bash
pytest -v
```

## Docker & Kubernetes

```bash
docker build -t ai-system-architecture -f docker/Dockerfile .
docker-compose up -d
kubectl apply -f k8s/
```
