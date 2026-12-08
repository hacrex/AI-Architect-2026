# Day 06 — MLOps Platform

## Model Registry & Deployment

A complete MLOps platform for experiment tracking, model registry, evaluation, deployment, and monitoring.

## Components

| Component | Purpose |
|-----------|---------|
| `app/main.py` | FastAPI app with experiment, registry, evaluation, deployment, monitoring endpoints |
| `app/experiment.py` | Experiment tracker |
| `app/registry.py` | Model registry with versioning and stage promotion |
| `app/evaluation.py` | Evaluation pipeline with quality/safety/cost/latency gates |
| `app/deployment.py` | Deployment engine with canary deployments |
| `app/monitoring.py` | Model health monitoring and drift detection |
| `app/models.py` | Pydantic models |
| `config/settings.py` | Registry, evaluation, deployment, and monitoring configuration |
| `pipelines/cicd_pipeline.py` | CI/CD pipeline definition |
| `pipelines/promotion.py` | Model promotion logic |

## Quick Start

```bash
cd 06-mlops-platform/sample-app
pip install -r requirements.txt
cp config/.env.example config/.env
python app/main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| POST | `/experiments` | Create experiment |
| GET | `/experiments` | List experiments |
| POST | `/registry/register` | Register a model |
| POST | `/deploy` | Deploy a model |
| POST | `/deploy/canary` | Canary deployment |
| POST | `/evaluate` | Run model evaluation |
| GET | `/monitor/{model}` | Check model health |

## Testing

```bash
pytest -v
```

## Docker & Kubernetes

```bash
docker build -t mlops-platform -f docker/Dockerfile .
docker-compose up -d
kubectl apply -f k8s/
```
