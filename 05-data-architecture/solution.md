# Day 05 — Exercise Solutions

## Chunking Strategy Answers

### Question: Which chunking strategy for which document type?
**Answer**:
- **Fixed chunking**: Logs, code, structured data where boundaries don't matter
- **Semantic chunking**: Articles, essays, narrative text where paragraph boundaries matter
- **Structure-aware chunking**: Markdown, HTML, documents with headings/sections

### Question: What is the impact of overlap?
**Answer**: Overlap (e.g., 50 tokens) prevents cutting sentences across chunks, improving retrieval quality. Too much overlap increases storage and processing cost with diminishing returns.

### Question: How do permissions work in vector search?
**Answer**: Store department/classification as metadata on each vector. At query time, filter vectors by user's permitted departments using metadata filters (e.g., `{"department": {"$in": ["engineering", "hr"]}}`).

## RAG Pipeline Sample

```python
# Permission-aware retrieval
results = vector_store.search(
    query_vector=embedding,
    top_k=10,
    filters={"department": {"$in": user.departments}}
)
```

## Key Takeaways
- Chunking strategy affects retrieval quality more than embedding model
- Overlap prevents context loss at chunk boundaries
- Permission-aware retrieval requires metadata on every vector
- Hybrid search (keyword + vector) often outperforms vector alone
