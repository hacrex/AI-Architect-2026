# Day 03 — Exercise Solutions

## Agent Classification Answers

### Question: How do you classify query intent?
**Answer**: Use an LLM classifier with few-shot examples:
- "support" → policies, how-to, procedures, general questions
- "billing" → invoices, refunds, payments, orders
- "tech" → code, debugging, deployment, architecture

### Question: When should you use multiple agents?
**Answer**: When a query spans multiple domains (e.g., "I need to update my billing address and fix a bug in my code"). Multi-agent adds complexity but improves domain-specific accuracy.

### Question: How do you prevent agent infinite loops?
**Answer**: Max steps limit (e.g., 5 steps), max tool calls (e.g., 10), timeout (30 seconds), circuit breaker on repeated failures, human escalation after N failures.

## Multi-Agent Orchestration Sample

```python
# Simple intent classification
def classify(query: str) -> str:
    billing_keywords = ["invoice", "refund", "payment", "charge", "bill"]
    tech_keywords = ["code", "bug", "deploy", "debug", "api", "error"]
    
    q = query.lower()
    if any(k in q for k in billing_keywords):
        return "billing"
    elif any(k in q for k in tech_keywords):
        return "tech"
    else:
        return "support"
```

## Key Takeaways
- Agents need clear system prompts and tool definitions
- Classification accuracy determines system quality
- Multi-agent adds overhead; use only when needed
- Always bound agent execution (steps, time, tool calls)
