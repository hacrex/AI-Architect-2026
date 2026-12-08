# Day-to-Day Dependency Map

Understanding how concepts build across the 12 days helps you prioritize and connect knowledge.

## Concept Flow

```
Day 01: Foundations
        │
        ▼
Day 02: AI/ML & LLM Fundamentals ──┐
        │                          │
        ▼                          │
Day 03: LLM Engineering (RAG,     │
        Agents, Tools)             │
        │                          │
        ▼                          │
Day 04: AI Infrastructure          │
        (GPU, Serving, K8s)        │
        │                          │
        ▼                          │
Day 05: Data Architecture          │
        (Chunking, Vectors,        │
         Retrieval, Permissions)   │
        │                          │
        ▼                          │
Day 06: MLOps Platform             │
        (Registry, Eval,           │
         Deployment, Monitoring)   │
        │                          │
        ▼                          │
Day 07: System Architecture        │
        (Full System Design)       │
        │                          │
        ▼                          │
Day 08: Technology Decisions       │
        (Build vs Buy, ADRs)       │
        │                          │
        ▼                          │
Day 09: Scale, Reliability & FinOps│
        (Cache, Circuit Breaker,   │
         Cost)                     │
        │                          │
        ▼                          │
Day 10: Observability              │
        (Metrics, Traces, SLOs)    │
        │                          │
        ▼                          │
Day 11: Security & Governance      │
        (Auth, PII, Audit)         │
        │                          │
        ▼                          │
Day 12: Business Architecture      │
        (ROI, Portfolio)           │
```

## What Carries Forward

| Concept | Introduced | Used In |
|---------|-----------|---------|
| Model Gateway | Day 01 | Days 02, 03, 04, 07, 09 |
| RAG Pipeline | Day 01 | Days 03, 05, 07 |
| Observability | Day 01 | Days 06, 07, 10 |
| Authentication | Day 01 | Days 05, 07, 11 |
| Vector Database | Day 01 | Days 03, 05, 07 |
| Kubernetes | Day 04 | Days 07, capstone |
| Circuit Breaker | Day 09 | Days 07, capstone |
| Semantic Cache | Day 09 | Days 07, capstone |
| ADRs | Day 08 | Capstone |
| Cost Modeling | Day 09 | Days 12, capstone |
| Threat Modeling | Day 11 | Capstone |

## Prerequisites by Day

| Day | Prerequisites | Builds On |
|-----|--------------|-----------|
| 01 | Basic Python, HTTP concepts | None |
| 02 | Day 01 (architect mindset) | Day 01 |
| 03 | Day 02 (LLM fundamentals) | Days 01, 02 |
| 04 | Day 03 (LLM engineering) | Days 01, 02, 03 |
| 05 | Day 04 (infrastructure) | Days 01, 02, 03, 04 |
| 06 | Day 05 (data architecture) | Days 01-05 |
| 07 | Day 06 (MLOps) | Days 01-06 |
| 08 | Day 07 (system architecture) | Days 01-07 |
| 09 | Day 08 (tech decisions) | Days 01-08 |
| 10 | Day 09 (scale & FinOps) | Days 01-09 |
| 11 | Day 10 (observability) | Days 01-10 |
| 12 | Day 11 (security) | Days 01-11 |

## Recommended Study Order

While the series is designed to be sequential, you can focus on specific tracks:

### Infrastructure Track
Day 01 → Day 04 → Day 05 → Day 07 → Day 09

### Security Track
Day 01 → Day 05 → Day 07 → Day 11

### Business Track
Day 01 → Day 08 → Day 09 → Day 12

### MLOps Track
Day 01 → Day 02 → Day 06 → Day 07 → Day 10
