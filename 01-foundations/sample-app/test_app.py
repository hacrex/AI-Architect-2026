"""Unit tests for the AI Knowledge Assistant (Day 01)."""

import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from fastapi.testclient import TestClient

from app.main import app
from app.models import QueryRequest, QueryResponse, HealthResponse
from app.model_gateway import ModelGateway, LLMResponse
from app.observability import MetricsCollector
from app.auth import User


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def mock_gateway():
    gateway = MagicMock(spec=ModelGateway)
    gateway.generate = AsyncMock(
        return_value=LLMResponse(
            answer="Test answer",
            model_used="gpt-4",
            tokens_used=100,
            finish_reason="completed",
        )
    )
    gateway.generate_stream = AsyncMock()
    gateway.health_check = MagicMock(
        return_value={
            "status": "healthy",
            "token_usage": {"primary": 0, "fallback": 0},
            "primary_model": "gpt-4",
            "fallback_model": "gpt-3.5-turbo",
        }
    )
    return gateway


@pytest.fixture
def mock_user():
    return User(
        user_id="user-001",
        is_admin=True,
        document_permissions=["hr", "engineering", "general"],
    )


class TestHealthEndpoint:
    def test_health_returns_healthy(self, client):
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "version" in data


class TestModelGateway:
    @pytest.mark.asyncio
    async def test_generate_returns_response(self, mock_gateway):
        result = await mock_gateway.generate(
            query="What is the leave policy?",
            context="Leave policy: 20 days per year.",
        )
        assert isinstance(result, LLMResponse)
        assert result.content == "Test answer"
        assert result.model_used == "gpt-4"

    def test_health_check(self, mock_gateway):
        health = mock_gateway.health_check()
        assert health["status"] == "healthy"


class TestMetricsCollector:
    def test_record_and_summary(self):
        metrics = MetricsCollector()
        metrics.record_request_latency(0.5)
        metrics.record_successful_query()
        summary = metrics.get_summary()
        assert summary["request_count"] == 1
        assert summary["success_count"] == 1
        assert "avg_latency_seconds" in summary


class TestUserPermissions:
    def test_has_permission_admin(self):
        user = User(user_id="admin", is_admin=True)
        assert user.has_permission("anything") is True

    def test_has_permission_specific(self):
        user = User(user_id="user", is_admin=False, document_permissions=["hr"])
        assert user.has_permission("hr") is True
        assert user.has_permission("finance") is False
