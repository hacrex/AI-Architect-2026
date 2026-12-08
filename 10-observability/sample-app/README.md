# Day 10 — AI Observability

## Metrics, Tracing, Alerts, SLOs & Drift Detection

A full-stack observability system for AI systems covering infrastructure, application, AI workflow, retrieval, agents, quality, and cost layers.

## Components

| Component | Purpose |
|-----------|---------|
| `app/main.py` | FastAPI app with all observability endpoints |
| `app/metrics.py` | Metrics collection and aggregation |
| `app/logger.py` | Structured logging |
| `app/tracer.py` | Distributed tracing |
| `app/llm_trace.py` | LLM call tracing with token details |
| `app/rag_monitor.py` | RAG monitoring and relevance tracking |
| `app/agent_trace.py` | Agent workflow tracing |
| `app/slo_manager.py` | SLO management and error budgets |
| `app/alert_manager.py` | Alert rules and evaluation |
| `app/drift_detector.py` | Drift detection for metrics |
| `app/models.py` | Pydantic models |
| `config/settings.py` | Metrics, logging, tracing, LLM, RAG, agent, SLO, alert, and drift configuration |
| `pipelines/observability_pipeline.py` | Observability pipeline |

## Quick Start

```bash
cd 10-observability/sample-app
pip install -r requirements.txt
cp config/.env.example config/.env
python app/main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| GET | `/metrics` | List metrics |
| GET | `/traces` | List traces |
| GET | `/llm/calls` | LLM call traces |
| GET | `/rag/summary` | RAG monitoring summary |
| GET | `/agents/summary` | Agent tracing summary |
| GET | `/slos` | SLO summary |
| GET | `/alerts` | List alerts |
| GET | `/drift` | Drift detection status |

## Testing

```bash
pytest -v
```

## Docker & Kubernetes

```bash
docker build -t ai-observability -f docker/Dockerfile .
docker-compose up -d
kubectl apply -f k8s/
```
