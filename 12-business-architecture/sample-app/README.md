# Day 12 — Business Alignment

## Portfolio Manager & Cost Model

A business architecture system for portfolio management, cost modeling, ROI calculation, ADR management, and executive briefs.

## Components

| Component | Purpose |
|-----------|---------|
| `app/main.py` | FastAPI app with portfolio, ADR, cost, metrics, trade-off, review, and brief endpoints |
| `app/portfolio.py` | Portfolio and use case management |
| `app/cost_model.py` | Cost modeling and annual cost calculation |
| `app/business_metrics.py` | Business value and satisfaction metrics |
| `app/adr.py` | ADR management for business decisions |
| `app/trade_off.py` | Trade-off analysis |
| `app/review.py` | Architecture review checklist |
| `app/executive_brief.py` | Executive brief generation |
| `app/orchestrator.py` | Portfolio orchestrator |
| `app/models.py` | Pydantic models |
| `config/settings.py` | Portfolio, cost, ROI, ADR, and review configuration |
| `pipelines/portfolio_pipeline.py` | Portfolio pipeline |

## Quick Start

```bash
cd 12-business-architecture/sample-app
pip install -r requirements.txt
cp config/.env.example config/.env
python app/main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| GET | `/portfolio/summary` | Portfolio summary |
| GET | `/portfolio/use-cases` | List use cases |
| GET | `/portfolio/prioritize` | Prioritize use cases |
| GET | `/adrs` | List ADRs |
| GET | `/costs/summary` | Cost summary |
| GET | `/metrics/summary` | Business metrics summary |
| GET | `/trade-offs` | List trade-offs |
| GET | `/reviews/checklist` | Architecture review checklist |
| GET | `/briefs` | List executive briefs |

## Testing

```bash
pytest -v
```

## Docker & Kubernetes

```bash
docker build -t business-architecture -f docker/Dockerfile .
docker-compose up -d
kubectl apply -f k8s/
```
