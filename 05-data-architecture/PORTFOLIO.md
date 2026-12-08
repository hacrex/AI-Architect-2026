# Day 05 — Portfolio Artifacts

## Required Artifacts

- [ ] Data pipeline diagram (ingestion → chunking → embedding → vector store → retrieval)
- [ ] Chunking strategy comparison (fixed vs semantic vs structure-aware on sample docs)
- [ ] Permission model (department metadata, filter queries by user access)
- [ ] Working RAG pipeline with permission-aware retrieval

## Suggested Additional Artifacts

- [ ] ADR: "Vector database selection (Qdrant vs Chroma vs pgvector)"
- [ ] RAG evaluation: Precision/recall@k on 20+ test queries
- [ ] Re-ranking: Cross-encoder re-ranker for top-k results
- [ ] Document lifecycle: Ingest, update, delete workflow

## Review Checklist

- [ ] Pipeline handles document updates (re-ingest with same ID)
- [ ] Pipeline handles document deletion (remove vectors by document ID)
- [ ] Retrieval filters by user permissions
- [ ] Multiple chunking strategies compared
