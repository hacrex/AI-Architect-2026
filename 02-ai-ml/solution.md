# Day 02 — Exercise Solutions

## Model Comparison Answers

### Question: When should you use a smaller model vs a larger model?
**Answer**: Use smaller models (GPT-3.5-turbo, Claude Haiku) for:
- Simple classification, extraction, summarization
- High-volume, low-complexity queries
- Cost-sensitive workloads
- Low-latency requirements

Use larger models (GPT-4, Claude Opus) for:
- Complex reasoning, coding, analysis
- Multi-step instructions
- Nuanced judgment calls
- Low-volume, high-value queries

### Question: What is the trade-off between context window and cost?
**Answer**: Larger context windows allow more document context but cost more per request (more input tokens) and increase latency. Architects must balance context size against cost and latency budgets.

### Question: When is RAG better than fine-tuning?
**Answer**: RAG is better when:
- Data changes frequently (no retraining needed)
- You need citations and source attribution
- You want to control what the model can access (permissions)
- Cost is a concern (no training cost)

Fine-tuning is better when:
- You need to teach the model a new style or format
- The task requires specialized reasoning not in base model
- You want to reduce prompt size (knowledge baked into weights)
- You have many similar examples (hundreds/thousands)

## Model Router Sample Decision Logic

```python
def route_query(query: str, word_count: int) -> str:
    if word_count < 50:
        return "gpt-3.5-turbo"  # Simple, cheap
    elif word_count < 200:
        return "gpt-4"  # Moderate complexity
    else:
        return "claude-3-opus"  # Complex, needs reasoning
```

## Key Takeaways
- Model selection is a cost/latency/quality trade-off
- Not every query needs the largest, most expensive model
- RAG and fine-tuning are complementary, not mutually exclusive
- Context window directly impacts cost and latency
