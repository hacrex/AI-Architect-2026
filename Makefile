.PHONY: help install lint test test-all format clean run docker-build docker-up

DAY ?= 01
APP_DIR := $(shell ls -d */ | grep "^$(DAY)-" | head -1)

help:
	@echo "AI Architect 2026 — Makefile"
	@echo ""
	@echo "Usage:"
	@echo "  make install          Install root dev dependencies"
	@echo "  make lint             Run ruff + black check"
	@echo "  make test             Run tests for current day"
	@echo "  make test-all         Run tests for all days"
	@echo "  make format           Format code with black + ruff"
	@echo "  make run DAY=01       Run sample app for a given day"
	@echo "  make docker-build     Build docker image for current day"
	@echo "  make clean            Remove caches and pyc files"

install:
	pip install -e ".[dev]"

lint:
	ruff check .
	ruff format --check .
	black --check .
	mypy .

format:
	ruff check --fix .
	ruff format .
	black .

test:
	@if [ -z "$(APP_DIR)" ]; then echo "No app found for day $(DAY)"; exit 1; fi
	cd "$(APP_DIR)sample-app" && pip install -r requirements.txt && pytest -v

test-all:
	@for dir in */sample-app; do \
		echo "=== Testing $$dir ==="; \
		(cd "$$dir" && pip install -r requirements.txt >/dev/null 2>&1 && pytest -v) || exit 1; \
	done

run:
	@if [ -z "$(APP_DIR)" ]; then echo "No app found for day $(DAY)"; exit 1; fi
	cd "$(APP_DIR)sample-app" && pip install -r requirements.txt && python app/main.py

docker-build:
	@if [ -z "$(APP_DIR)" ]; then echo "No app found for day $(DAY)"; exit 1; fi
	docker build -t ai-architect-2026-day$(DAY) -f "$(APP_DIR)sample-app/docker/Dockerfile" "$(APP_DIR)sample-app"

docker-up:
	docker-compose up -d

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null; true
	find . -type f -name "*.pyc" -delete 2>/dev/null; true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null; true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null; true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null; true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null; true
