# Scale, Reliability & AI FinOps

## 📚 Day Overview

| Attribute | Value |
|-----------|-------|
| **Estimated Time** | 60-90 minutes |
| **Prerequisites** | Day 08 completed (technology decisions, build vs buy, ADRs) |
| **Learning Objectives** | By the end of today, you will be able to: <br>1. Design horizontal scaling and autoscaling policies <br>2. Implement circuit breakers, fallback routing, and rate limiting <br>3. Build semantic caching for cost optimization <br>4. Create AI cost models and FinOps tracking <br>5. Plan capacity for peak traffic scenarios |

**Knowledge Check** (5 questions):
1. What is the difference between horizontal and vertical scaling?
2. How does a circuit breaker prevent cascading failures?
3. What is semantic caching, and how does it differ from exact-match caching?
4. What are the main cost drivers in AI systems?
5. How do you calculate capacity for 10x traffic growth?

**Discussion Prompts**:
- Your circuit breaker opens during a minor incident. Traffic drops to zero. How do you tune it to avoid over-correction?
- Semantic caching saves 30% on model costs but adds 100ms latency. Is it worth it?

**Prerequisites Check**: Day 08 concepts (build vs buy, decision matrices, ADRs) are assumed.

---

## Objective

Design AI systems that remain reliable and financially sustainable as usage grows.

## Scale

Study:

- horizontal scaling
- autoscaling
- queues
- backpressure
- load balancing
- batching
- rate limiting

## Reliability

Design:

- retries
- timeouts
- circuit breakers
- fallback routing
- graceful degradation
- disaster recovery

AI adds special problems:

- variable inference latency
- nondeterministic output
- provider limits
- GPU contention

## AI FinOps

Track:

- tokens
- requests
- inference compute
- GPU utilization
- retrieval costs
- storage
- network
- provider spend

## Semantic caching

Understand how semantic similarity can allow a system to reuse previous responses and reduce latency and model spend.

## ✅ Knowledge Check Answers

1. **Horizontal vs Vertical**: Horizontal = more instances (stateless, unlimited). Vertical = bigger instance (stateful, limited by hardware, requires downtime).
2. **Circuit Breaker**: Count failures, open after threshold (reject all requests, fail fast), half-open after timeout (test recovery).
3. **Semantic Cache**: Returns cached response for semantically similar queries (not just exact match). Exact-match only helps for identical queries.
4. **AI Cost Drivers**: Model API calls (tokens), inference infrastructure (GPUs), vector database, storage, observability.
5. **Capacity for 10x Traffic**: Current baseline × 10, add headroom (20%), identify bottlenecks (GPU memory, vector DB QPS, model API rate limits).

## 💬 Discussion Prompts (with guidance)

- **Circuit breaker over-correcting**: Tune failure threshold higher, recovery timeout shorter, half-open max calls higher, use sliding window instead of cumulative count.
- **Semantic caching +100ms latency**: Worth it if model call is >1 second (net savings). Not worth it for sub-100ms models.

## ⏰ Time-Boxed Milestones (60-90 minutes)

| Time | Activity |
|------|----------|
| 0-10 min | Read Day Overview and Learning Objectives |
| 10-35 min | Read scaling, circuit breakers, rate limiting, semantic caching |
| 35-45 min | Complete Knowledge Check (self-assess) |
| 45-65 min | Read cost modeling, FinOps, capacity planning |
| 65-75 min | Review Key Takeaways |
| 75-90 min | Move to `exercise.md` and start reliability patterns |

