# Day 03 — LLM Engineering

## Multi-Agent System with Tools

A multi-agent orchestration system demonstrating RAG, tool calling, agent routing, and context engineering.

## Components

| Component | Purpose |
|-----------|---------|
| `app/main.py` | FastAPI app with `/query`, `/query/stream` endpoints |
| `app/orchestrator.py` | Routes queries to appropriate agents, handles multi-agent flows |
| `app/agents/base.py` | Base agent class |
| `app/agents/support.py` | Support agent for general questions |
| `app/agents/billing.py` | Billing agent for payment inquiries |
| `app/agents/tech.py` | Tech agent for technical questions |
| `app/tools/base.py` | Base tool class |
| `app/tools/search_docs.py` | Document search tool |
| `app/tools/lookup_orders.py` | Order lookup tool |
| `app/tools/code_search.py` | Code search tool |
| `app/models.py` | Pydantic models |
| `config/settings.py` | Agent and context configuration |

## Quick Start

```bash
cd 03-llm-engineering/sample-app
pip install -r requirements.txt
cp config/.env.example config/.env
python app/main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check with agent status |
| POST | `/query` | Query routed to appropriate agent |
| POST | `/query/stream` | Streaming multi-agent response |

## Testing

```bash
pytest -v
```

## Docker & Kubernetes

```bash
docker build -t multi-agent-system -f docker/Dockerfile .
docker-compose up -d
kubectl apply -f k8s/
```
