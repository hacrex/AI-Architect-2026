"""Unit tests for AI/ML Model Comparison & Routing (Day 02)."""

import pytest
from unittest.mock import MagicMock, AsyncMock, patch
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


class TestModelRouter:
    def test_router_importable(self):
        from app.model_router import router
        assert router is not None


class TestModelGateway:
    def test_gateway_importable(self):
        from app.model_gateway import model_gateway
        assert model_gateway is not None
