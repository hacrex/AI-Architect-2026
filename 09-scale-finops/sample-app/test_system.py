"""Unit tests for Scale, Reliability & AI FinOps (Day 09)."""

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    return TestClient(app)


class TestHealthEndpoint:
    def test_health_returns_healthy(self, client):
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"


class TestSemanticCache:
    def test_cache_importable(self):
        from app.semantic_cache import SemanticCache
        cache = SemanticCache()
        assert cache is not None


class TestFallbackRouter:
    def test_router_importable(self):
        from app.fallback_router import FallbackRouter
        router = FallbackRouter()
        assert router is not None


class TestCircuitBreaker:
    def test_cb_importable(self):
        from app.circuit_breaker import CircuitBreaker
        cb = CircuitBreaker("test", failure_threshold=3, recovery_timeout=30)
        assert cb is not None


class TestRateLimiter:
    def test_rate_limiter_importable(self):
        from app.rate_limiter import RateLimiter
        rl = RateLimiter(capacity=10, refill_rate=1)
        assert rl is not None


class TestCostTracker:
    def test_cost_tracker_importable(self):
        from app.cost_tracker import CostTracker
        ct = CostTracker()
        assert ct is not None


class TestCapacityPlanner:
    def test_planner_importable(self):
        from app.capacity_planner import CapacityPlanner
        cp = CapacityPlanner()
        assert cp is not None
