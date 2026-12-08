# Day 10 — Exercise Solutions

## Observability Answers

### Question: What are the four golden signals?
**Answer**: Latency, Traffic, Errors, Saturation (from SRE book). These tell you if your service is healthy.

### Question: What is a trace vs a span?
**Answer**: A trace is the complete journey of a request through a distributed system. A span is one operation within that trace (e.g., "vector search", "LLM inference").

### Question: What is an SLO vs an SLI?
**Answer**: SLI is a measurement (e.g., 99.5% of requests < 2s). SLO is a target (e.g., 99% of requests < 2s). Error budget = 100% - SLO.

### Question: What is drift detection?
**Answer**: Monitoring for statistical changes in model inputs, outputs, or behavior over time. Indicates model degradation or data distribution shift.

## SLO Sample

```yaml
slo:
  name: "Query Success Rate"
  target: 99.0%
  window: 30 days
  metric: successful_queries / total_queries
  alert_burn_rate: 14.4  # Burn through error budget 14.4x faster
```

## Key Takeaways
- You can't manage what you don't measure
- AI observability needs model-specific metrics (tokens, cost, groundedness)
- SLOs define what "good enough" looks like
- Drift detection catches silent failures
