# Day 09 — Portfolio Artifacts

## Required Artifacts

- [ ] Reliability architecture diagram (circuit breakers, fallbacks, rate limiters, cache)
- [ ] Cost model (per-request cost, monthly projection, budget alerts)
- [ ] Scaling plan (autoscaling triggers, capacity planning, bottleneck analysis)
- [ ] Working scale/FinOps app with cache, circuit breaker, rate limiter, cost tracker

## Suggested Additional Artifacts

- [ ] Chaos engineering: Failure injection test results
- [ ] Cost optimization: Before/after caching cost comparison
- [ ] Runbook: Pager duty rotation, incident response for top failures
- [ ] Capacity plan: 3x, 10x traffic projections

## Review Checklist

- [ ] Semantic cache has similarity threshold and TTL
- [ ] Circuit breaker has failure threshold, recovery timeout, half-open state
- [ ] Rate limiter uses token bucket algorithm
- [ ] Cost tracker records per-request cost by provider/model
