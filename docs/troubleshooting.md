# Troubleshooting Guide

Common issues and their solutions for the AI Architect 2026 sample apps.

## General Issues

### "ModuleNotFoundError: No module named 'fastapi'"
**Cause**: Dependencies not installed.
**Fix**:
```bash
cd <day-folder>/sample-app
pip install -r requirements.txt
```

### "ModuleNotFoundError: No module named 'common'"
**Cause**: The shared `common/` package is not on the Python path.
**Fix**: Install the common package in editable mode:
```bash
pip install -e ./common
```
Or run from the repo root where `common/` is accessible.

### "OPENAI_API_KEY is required but not set"
**Cause**: Missing API key in environment.
**Fix**:
```bash
cp config/.env.example config/.env
# Edit config/.env and add your OPENAI_API_KEY
```

### "Port 8000 already in use"
**Cause**: Another process is using the port.
**Fix**:
```bash
# Find the process
lsof -i :8000
# Kill it
kill -9 <PID>
# Or use a different port
uvicorn app.main:app --port 8001
```

### "chromadb installation failed"
**Cause**: chromadb requires compiling native extensions on some Python versions.
**Fix**:
```bash
# Upgrade pip and install pre-built wheels
pip install --upgrade pip
pip install chromadb==0.5.5 --only-binary=:all:
```

## Per-App Issues

### Day 01 — Foundations

**Issue**: `/query` returns 500 with "Internal server error"
**Cause**: Missing or invalid OpenAI API key, or rate limit exceeded.
**Fix**: Verify `OPENAI_API_KEY` in `config/.env`. Check OpenAI account quota.

**Issue**: `/health` reports model_gateway as "degraded"
**Cause**: Primary or fallback client missing API key.
**Fix**: Ensure `OPENAI_API_KEY` is set in environment.

### Day 02 — AI/ML & LLM

**Issue**: Model comparison returns empty responses
**Cause**: API key missing or model name invalid.
**Fix**: Verify `OPENAI_API_KEY` and `ANTHROPIC_API_KEY` if using Claude models.

### Day 03 — LLM Engineering

**Issue**: Orchestrator classification always returns "support"
**Cause**: LLM call failed and fell back to default.
**Fix**: Check API key and model availability. Review logs for classification errors.

### Day 04 — AI Infrastructure

**Issue**: Inference server fails to load model
**Cause**: Model name not found or insufficient memory.
**Fix**: Verify `MODEL_NAME` in settings. Reduce `MAX_TOKENS` or `BATCH_SIZE`.

**Issue**: GPU not detected
**Cause**: No CUDA-capable GPU or drivers not installed.
**Fix**: Set `MODEL_DEVICE=cpu` for CPU-only environments.

### Day 05 — Data Architecture

**Issue**: Vector search returns no results
**Cause**: No documents ingested, or embedding dimension mismatch.
**Fix**: Run `scripts/ingest.py` first. Verify `EMBEDDING_DIMENSIONS` matches vector store config.

**Issue**: ChromaDB persistent directory permission error
**Cause**: The app cannot write to `./data/chroma`.
**Fix**: `chmod 755 ./data/chroma` or change `CHROMA_PERSIST_DIR`.

### Day 06 — MLOps Platform

**Issue**: Model registry database locked
**Cause**: SQLite concurrent access issue.
**Fix**: Use `REGISTRY_BACKEND=postgres` for production. For development, ensure only one instance runs.

### Day 07 — System Architecture

**Issue**: Security context not found for user
**Cause**: User ID not in the mock identity provider.
**Fix**: Add user to `security.identity_provider` in `app/security.py`.

### Day 08 — Technology Decisions

**Issue**: Decision matrix scores don't update
**Cause**: Caching or state not persisted.
**Fix**: Restart the app. Decision state is in-memory by default.

### Day 09 — Scale, Reliability & FinOps

**Issue**: Circuit breaker stays open
**Cause**: Recovery timeout not elapsed.
**Fix**: Wait for `CB_RECOVERY_TIMEOUT_SECONDS` or call `POST /circuit-breakers/{name}/reset`.

**Issue**: Rate limiter blocks all requests
**Cause**: Capacity too low for traffic volume.
**Fix**: Increase `RATE_LIMIT_REQUESTS_PER_MINUTE` in settings.

### Day 10 — Observability

**Issue**: No traces appearing
**Cause**: `TRACE_SAMPLE_RATE` set too low.
**Fix**: Set `TRACE_SAMPLE_RATE=1.0` for development.

### Day 11 — Security & Governance

**Issue**: All prompts blocked by prompt guard
**Cause**: `PROMPT_BLOCKED_PATTERNS` too aggressive.
**Fix**: Review and adjust patterns in `config/.env`.

**Issue**: PII detection missing emails
**Cause**: `PII_DETECT_EMAIL=false`.
**Fix**: Set `PII_DETECT_EMAIL=true` in settings.

### Day 12 — Business Architecture

**Issue**: ROI calculation shows negative values
**Cause**: Costs exceed benefits in the model.
**Fix**: Adjust `DEFAULT_DISCOUNT_RATE` or benefit assumptions in the cost model.

## Docker Issues

### "Docker build failed"
**Cause**: Dockerfile COPY fails or requirements.txt missing.
**Fix**: Ensure you're running from the `sample-app/` directory. Check `docker/Dockerfile` paths.

### "Health check failing in container"
**Cause**: App not ready within the health check interval.
**Fix**: Increase `start_period` in docker-compose or check app logs:
```bash
docker-compose logs app
```

## Kubernetes Issues

### "ImagePullBackOff"
**Cause**: Container image not built or not available.
**Fix**: Build and tag the image locally:
```bash
docker build -t <app-name>:latest -f docker/Dockerfile .
```

### "CrashLoopBackOff"
**Cause**: App crashes on startup.
**Fix**: Check pod logs:
```bash
kubectl logs -n ai-apps -l app=<app-name>
```

## Getting Help

1. Check the troubleshooting section above
2. Review app logs: `docker-compose logs` or `kubectl logs`
3. Open a GitHub issue with: error message, steps to reproduce, day/module, OS, Python version
4. Search existing issues before creating new ones
