# Frequently Asked Questions

## General

### Q: Do I need to be an ML expert to take this series?
**A**: No. This series is designed for engineers who want to design AI systems, not build models from scratch. You need enough ML understanding to make architecture decisions, not implement transformers.

### Q: What programming language do I need?
**A**: Python. All sample apps are Python/FastAPI. You should be comfortable with Python basics (classes, async/await, Pydantic).

### Q: Do I need an OpenAI API key?
**A**: For most days, yes. Some apps have mock modes. Set `OPENAI_API_KEY` in `config/.env`. See `.env.example` for each app.

### Q: Can I run these without a GPU?
**A**: Yes. Day 04 supports CPU mode (`MODEL_DEVICE=cpu`). All other days work without GPU.

### Q: How much time per day?
**A**: 60-120 minutes per day. Some exercises may take longer if you're building portfolio artifacts.

### Q: Do I need to complete days in order?
**A**: Recommended but not required. See `docs/dependency-map.md` for what builds on what.

---

## Day-Specific

### Q: Day 01 — What if chromadb won't install?
**A**: Try `pip install chromadb==0.5.5 --only-binary=:all:` or upgrade pip first.

### Q: Day 03 — My orchestrator always routes to "support"
**A**: The LLM classification call may be failing. Check your API key and review error logs.

### Q: Day 05 — Vector search returns nothing
**A**: Make sure you've ingested documents first using `scripts/ingest.py`.

### Q: Day 09 — Circuit breaker stays open too long
**A**: Adjust `CB_RECOVERY_TIMEOUT_SECONDS` or manually reset via the API.

### Q: Day 11 — Prompt guard blocks legitimate queries
**A**: Review `PROMPT_BLOCKED_PATTERNS` in `config/.env`. Some patterns may be too broad.

---

## Deployment

### Q: Can I deploy these to Kubernetes?
**A**: Yes. Each app has `k8s/` with Deployment, Service, and HPA manifests.

### Q: Do I need Docker?
**A**: Recommended but optional. You can run apps directly with `python app/main.py`.

### Q: How do I set environment variables in production?
**A**: Use Kubernetes secrets, Docker secrets, or your cloud provider's secret manager. Never commit `.env` files.

---

## Portfolio

### Q: What counts as a portfolio artifact?
**A**: Architecture diagrams, ADRs, cost models, threat models, observability plans, working sample apps, and written architecture notes.

### Q: Do I need to publish my portfolio publicly?
**A**: Not required, but a GitHub repository with your work is a great way to show employers.
