# Day 01 — Exercise Solutions

## Artifact 1 — Architecture Diagram (Sample)

```mermaid
graph TB
    Employee((Employee))
    SSO[SSO / Okta / Azure AD]
    APIGW[API Gateway]
    Auth[AuthN/AuthZ]
    AIApp[AI Application Service]
    ModelGW[Model Gateway]
    VectorDB[(Vector DB - Qdrant/Chroma)]
    DocStore[(Document Store - S3)]
    LLM1[OpenAI GPT-4]
    LLM2[Anthropic Claude]
    LLM3[Self-hosted Llama via vLLM]
    Obs[Observability - OTel/Grafana]

    Employee -->|HTTPS/JWT| APIGW
    APIGW -->|Validate Token| SSO
    APIGW -->|Rate Limit| Auth
    Auth -->|Security Context| AIApp
    AIApp -->|Embedding Query| ModelGW
    AIApp -->|Vector Search| VectorDB
    ModelGW -->|Inference| LLM1
    ModelGW -->|Inference| LLM2
    ModelGW -->|Inference| LLM3
    AIApp -->|Store Documents| DocStore
    AIApp -->|Metrics/Traces| Obs

    style Employee fill:#e1f5e1,stroke:#333
    style APIGW fill:#fff4e1,stroke:#333
    style ModelGW fill:#e1e1ff,stroke:#333
```

## Artifact 2 — Architecture Notes (Outline)

### Problem
Enterprise employees need fast, accurate answers from internal documentation across HR, Engineering, Finance, and Legal departments.

### Requirements
- **Functional**: Natural language queries, source citations, permission-aware access, document ingestion
- **Non-functional**: p95 latency < 2s, 99.9% availability, < $2 cost per task
- **Security**: SSO authentication, department-level authorization, PII redaction, audit logging
- **Cost**: Daily token budget of 1M tokens, semantic caching for 30-40% cost reduction

### Components
| Component | Responsibility |
|-----------|---------------|
| API Gateway | Request routing, rate limiting, SSL termination |
| Auth Layer | SSO integration, JWT validation, role-based access |
| AI Application | Query orchestration, context assembly, response generation |
| Model Gateway | Provider abstraction, fallback routing, cost tracking, semantic cache |
| Vector Database | Embedding storage and similarity search |
| Document Store | Raw document storage and versioning |
| Observability | Metrics, logs, traces, alerting |

### Data Flow
1. User submits query via web interface
2. API Gateway authenticates via SSO/JWT
3. Auth layer checks department permissions
4. AI Application generates embedding and queries vector DB
5. Vector DB returns relevant document chunks
6. Model Gateway routes to appropriate LLM provider
7. LLM generates answer with citations
8. Response returns to user with sources

### Dependencies
- SSO/Identity Provider (Okta/Azure AD)
- LLM Providers (OpenAI, Anthropic, self-hosted)
- Vector Database (Qdrant/Chroma)
- Object Storage (S3)
- Monitoring (Prometheus/Grafana)

### Security
- Authentication: SSO with JWT tokens
- Authorization: Department-based RBAC via OPA
- Data Protection: Encryption at rest and in transit
- Audit: All queries logged with user ID, model, tokens, cost

### Failure Scenarios
| Component | Failure | Degradation | Recovery |
|-----------|---------|-------------|----------|
| LLM Provider | Down | Fallback to secondary provider | Circuit breaker, retry |
| Vector DB | Down | Return cached responses or "no results" | Replication, read replicas |
| API Gateway | Down | Service unavailable | Multiple gateway instances, load balancer |
| Auth Service | Down | Cannot authenticate new requests | Token caching, short outage window |

## Artifact 3 — Answers to 17 Questions

### Architecture
1. **Why API Gateway?** Single entry point for auth, rate limiting, SSL, routing — centralizes cross-cutting concerns.
2. **Why Model Gateway?** Abstraction over multiple LLM providers enables fallback, cost tracking, and no vendor lock-in.
3. **Where auth?** At the API Gateway edge, before any business logic.
4. **Where authorization?** In the AI Application layer, after authentication, using user context.
5. **Where conversation state?** In a session store (Redis) keyed by conversation ID.

### Data
6. **Document storage?** Object storage (S3) for raw documents, vector DB for embeddings.
7. **Embeddings?** Vector database (Qdrant/Chroma/Pinecone).
8. **Document updates?** Re-ingest: delete old vectors by document ID, add new vectors.
9. **Document deletion?** Delete from object storage and remove all vectors with matching document ID.

### Reliability
10. **LLM provider down?** Fallback to secondary provider via Model Gateway circuit breaker.
11. **Vector DB down?** Serve from semantic cache or return graceful degradation message.
12. **Slow model?** Timeout after configured threshold, return partial response or fallback.

### Security
13. **Can every employee access every document?** No — department-level authorization via vector DB metadata filters.
14. **Prevent sensitive data in prompts?** PII detection before prompt reaches model, output filtering on response.

### Cost
15. **Usage increases 100x?** Auto-scale gateway and app pods, rely on semantic cache, route simple queries to cheaper models.
16. **Control token consumption?** Max tokens per request, daily budget, semantic caching, model routing by complexity.

### Business
17. **Know system is useful?** Track task success rate, resolution time, user adoption, cost per task, human escalation rate.

## Key Takeaways
- Architecture diagrams communicate design decisions visually
- Every component has trade-offs — document them
- Design the failure path, not just the happy path
- Loose coupling via Model Gateway enables provider flexibility
- Authorization-aware retrieval is critical for enterprise RAG
