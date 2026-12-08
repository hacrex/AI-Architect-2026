"""Unit tests for AI Infrastructure Inference Server (Day 04)."""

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


class TestInferenceEngine:
    def test_engine_importable(self):
        from app.inference import InferenceEngine, BatchScheduler
        assert InferenceEngine is not None
        assert BatchScheduler is not None
