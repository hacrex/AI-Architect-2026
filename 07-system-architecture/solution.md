# Day 07 — Exercise Solutions

## System Design Answers

### Question: How do you design for failure?
**Answer**: Identify each component's failure mode, design degradation strategies:
- LLM provider down → fallback to secondary provider
- Vector DB down → serve from cache, graceful message
- Gateway down → load balancer routes to healthy instances
- Auth service down → cached tokens allow limited access

### Question: How do you design for scale?
**Answer**: Horizontal stateless app tier, read replicas for vector DB, rate limiting, semantic caching, async processing for long tasks, CDN for static assets.

### Question: How do you design for cost?
**Answer**: Model routing by complexity, semantic caching, spot instances for batch, right-sized instances, daily token budgets, cost alerts.

## Full System Architecture Sample

```mermaid
graph TB
    User((User))
    WAF[WAF]
    APIGW[API Gateway]
    AIGW[AI Gateway]
    RAG[RAG Pipeline]
    Agents[Agent System]
    ModelGW[Model Gateway]
    VectorDB[(Vector DB)]
    Cache[(Redis Cache)]
    Obs[Observability]

    User --> WAF
    WAF --> APIGW
    APIGW --> AIGW
    AIGW --> RAG
    AIGW --> Agents
    AIGW --> ModelGW
    RAG --> VectorDB
    RAG --> Cache
    ModelGW --> Cache
    ModelGW --> LLM1[OpenAI]
    ModelGW --> LLM2[Anthropic]
    ModelGW --> LLM3[vLLM]
    AIGW --> Obs
```

## Key Takeaways
- Every layer needs failure handling
- Cache at multiple levels (semantic, response, embedding)
- Observability is not optional — it's how you know if the system works
- Cost control requires visibility at every layer
