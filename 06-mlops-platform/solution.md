# Day 06 — Exercise Solutions

## Model Registry Answers

### Question: What stages should a model go through?
**Answer**: Development → Staging → Production → Archived. Optional: Canary for gradual rollout.

### Question: What quality gates should block promotion?
**Answer**: Quality (accuracy > 85%), Safety (toxicity < 5%), Cost (per-request < $0.01), Latency (p95 < 2s).

### Question: How does canary deployment work?
**Answer**: Route 5% of traffic to new model, monitor metrics for 60 minutes, if healthy increase to 25%, then 100%. If metrics degrade, rollback immediately.

## CI/CD Pipeline Sample

```yaml
stages:
  - train: Train model on training dataset
  - evaluate: Run quality/safety/cost/latency gates
  - register: Register model if gates pass
  - deploy-staging: Deploy to staging environment
  - canary: Route 5% traffic, monitor
  - deploy-production: Route 100% traffic if healthy
```

## Key Takeaways
- Quality gates prevent bad models from reaching production
- Canary deployments reduce risk of bad releases
- Model lineage (training data → model → deployment) is essential for audit
- Drift detection catches model degradation before users notice
