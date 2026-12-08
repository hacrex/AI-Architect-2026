# Day 11 — Security & Governance

## Auth, Prompt Guard, PII, Audit & Compliance

A secure AI architecture with authentication, authorization, prompt injection protection, PII detection, audit logging, and compliance.

## Components

| Component | Purpose |
|-----------|---------|
| `app/main.py` | FastAPI app with auth, prompt check, agent action, governance, risk, compliance, and audit endpoints |
| `app/auth.py` | Authentication with token-based access |
| `app/prompt_guard.py` | Prompt injection detection and blocking |
| `app/data_classifier.py` | Data classification (public, internal, confidential, restricted) |
| `app/audit_logger.py` | Audit logging with redaction |
| `app/compliance.py` | Compliance checklist (SOC 2, EU AI Act, NIST) |
| `app/risk_engine.py` | Risk assessment and threat modeling |
| `app/agent_permissions.py` | Agent tool permissions and human approval |
| `app/governance.py` | AI governance system management |
| `app/models.py` | Pydantic models |
| `config/settings.py` | Auth, prompt guard, classification, PII, agent, audit, risk, and compliance configuration |
| `pipelines/security_pipeline.py` | Security processing pipeline |

## Quick Start

```bash
cd 11-security-governance/sample-app
pip install -r requirements.txt
cp config/.env.example config/.env
python app/main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| POST | `/auth/login` | Authenticate user |
| POST | `/prompt/check` | Check prompt for injection/PII |
| POST | `/agent/action` | Check agent action permissions |
| GET | `/governance/summary` | Governance summary |
| GET | `/risk/threats` | List threats |
| GET | `/compliance/checklist` | Compliance checklist |
| GET | `/audit/logs` | Audit log entries |

## Testing

```bash
pytest -v
```

## Docker & Kubernetes

```bash
docker build -t security-governance -f docker/Dockerfile .
docker-compose up -d
kubectl apply -f k8s/
```
