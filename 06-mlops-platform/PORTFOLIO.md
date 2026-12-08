# Day 06 — Portfolio Artifacts

## Required Artifacts

- [ ] MLOps pipeline diagram (experiment → registry → evaluation → deployment → monitoring)
- [ ] Quality gate thresholds (accuracy, safety, cost, latency)
- [ ] Canary deployment strategy (traffic percentages, observation period)
- [ ] Working MLOps platform with registry and evaluation

## Suggested Additional Artifacts

- [ ] ADR: "Model registry backend (SQLite vs PostgreSQL vs MLflow)"
- [ ] Drift detection: Baseline vs production metric comparison
- [ ] Rollback procedure: Steps to revert a bad deployment
- [ ] Model lineage: Training data version → model version → deployment

## Review Checklist

- [ ] Evaluation gates include quality AND safety AND cost AND latency
- [ ] Canary has defined rollback criteria
- [ ] Model versions are tracked and immutable
- [ ] Monitoring alerts on model degradation
