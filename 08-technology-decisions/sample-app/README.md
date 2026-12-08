# Day 08 — Technology Selection & Build vs Buy

## Decision Engine & ADR Manager

A system for technology selection decisions, Build vs Buy analysis, ADR management, and constraint validation.

## Components

| Component | Purpose |
|-----------|---------|
| `app/main.py` | FastAPI app with decision matrices, ADR, Build vs Buy, and constraint endpoints |
| `app/decision_engine.py` | Weighted decision matrix engine |
| `app/adr_manager.py` | Architecture Decision Record manager |
| `app/build_buy_analyzer.py` | Build vs Buy cost analysis |
| `app/constraint_validator.py` | Hard/soft constraint validation |
| `app/models.py` | Pydantic models |
| `config/settings.py` | Decision, Build vs Buy, constraint, and budget configuration |
| `pipelines/decision_pipeline.py` | Decision evaluation pipeline |

## Quick Start

```bash
cd 08-technology-decisions/sample-app
pip install -r requirements.txt
cp config/.env.example config/.env
python app/main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| GET | `/decisions/matrices` | List decision matrices |
| POST | `/decisions/matrices/{id}/score` | Score an option |
| GET | `/adr` | List ADRs |
| POST | `/adr` | Create an ADR |
| GET | `/build-buy` | List Build vs Buy analyses |
| GET | `/constraints` | List constraints |
| GET | `/architecture/overview` | Architecture overview |

## Testing

```bash
pytest -v
```

## Docker & Kubernetes

```bash
docker build -t technology-decisions -f docker/Dockerfile .
docker-compose up -d
kubectl apply -f k8s/
```
