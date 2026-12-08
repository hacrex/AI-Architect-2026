# Day 02 — AI/ML & LLM Fundamentals

## Model Comparison & Routing

A system for comparing LLM models and automatically routing queries to the most appropriate model based on complexity.

## Components

| Component | Purpose |
|-----------|---------|
| `app/main.py` | FastAPI app with `/query`, `/query/auto`, `/compare`, `/benchmark`, `/models` |
| `app/model_router.py` | Routes queries to models based on complexity analysis |
| `app/model_gateway.py` | Model gateway with provider abstraction |
| `app/model_comparator.py` | Compares responses across multiple models |
| `app/models.py` | Pydantic models for requests/responses |
| `config/settings.py` | Configuration with model cost/latency characteristics |

## Quick Start

```bash
cd 02-ai-ml/sample-app
pip install -r requirements.txt
cp config/.env.example config/.env
python app/main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| POST | `/query` | Query with specific model |
| POST | `/query/auto` | Auto-routed query based on complexity |
| POST | `/compare` | Compare multiple models side by side |
| POST | `/benchmark` | Run benchmark against test prompts |
| GET | `/models` | List available models with characteristics |
| GET | `/metrics` | Usage metrics |

## Testing

```bash
pytest -v
```

## Docker & Kubernetes

```bash
docker build -t model-comparator-router -f docker/Dockerfile .
docker-compose up -d
kubectl apply -f k8s/
```
