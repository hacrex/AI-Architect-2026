# Contributing to AI Architect 2026

Thank you for wanting to contribute! This repository is a 12-day AI Architecture learning series.

## Getting Started

```bash
# Clone the repository
git clone <repo-url>
cd AI-Architect-2026

# Install dev dependencies
make install

# Set up pre-commit hooks
pre-commit install
```

## Repository Structure

```
01-foundations/          Day 01: Foundations for AI Architecture
02-ai-ml/               Day 02: AI/ML & LLM Fundamentals
03-llm-engineering/     Day 03: LLM Engineering (RAG, Agents, Tools)
04-ai-infrastructure/   Day 04: AI Infrastructure
05-data-architecture/   Day 05: Data Architecture
06-mlops-platform/      Day 06: MLOps Platform
07-system-architecture/ Day 07: AI System Architecture
08-technology-decisions Day 08: Technology Selection & ADRs
09-scale-finops/        Day 09: Scale, Reliability & FinOps
10-observability/       Day 10: AI Observability
11-security-governance/ Day 11: Security & Governance
12-business-architecture Day 12: Business Alignment
common/                 Shared components across all sample apps
architecture/           Architecture diagrams (Mermaid)
capstone/               Capstone reference architecture
Site/                   Documentation website
```

## Development Workflow

### Running a specific day's sample app
```bash
make run DAY=01
```

### Running tests for a specific day
```bash
make test DAY=01
```

### Running all tests
```bash
make test-all
```

### Linting
```bash
make lint
```

### Formatting
```bash
make format
```

### Cleaning caches
```bash
make clean
```

## Code Standards

- Python 3.10+
- Type hints on all public functions
- Docstrings for classes and public methods
- Pydantic models for all API request/response shapes
- `ruff` for linting and formatting
- `black` for code formatting
- `mypy` for type checking
- `pytest` for testing

## Adding a New Feature

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make your changes
3. Run linting: `make lint`
4. Run tests: `make test-all`
5. Commit: `git commit -m "feat: your feature description"`
6. Push and open a Pull Request

## Architecture Decisions

All significant architecture decisions should be documented as ADRs (Architecture Decision Records). See `capstone/ADRs/` for examples.

## License

This project is part of the AI Architect 2026 learning series.
