# Day 09 — Exercise Solutions

## Scaling Answers

### Question: When to scale horizontally vs vertically?
**Answer**: Scale horizontally (more instances) for stateless app tier — unlimited scaling, no downtime. Scale vertically (bigger instance) for stateful services (databases) — limited by hardware, requires downtime.

### Question: What is backpressure?
**Answer**: Backpressure is when a downstream service signals upstream to slow down (HTTP 429, queue full, circuit breaker open). Prevents cascading failures.

### Question: How does semantic caching save cost?
**Answer**: Semantic cache returns stored responses for similar queries (not just exact matches). If 30% of queries are semantically similar to previous ones, you save 30% on model API calls.

## Circuit Breaker Sample

```python
states = ["closed", "open", "half_open"]
# Closed: normal operation, count failures
# Open: reject all requests, fail fast
# Half-open: allow limited requests to test recovery
```

## Key Takeaways
- Cache before calling the model (biggest cost savings)
- Circuit breakers prevent cascading failures
- Rate limiting protects against abuse and cost spikes
- Autoscaling should react to metrics, not just CPU
