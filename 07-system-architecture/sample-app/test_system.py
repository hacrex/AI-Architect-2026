"""Unit tests for AI System Architecture (Day 07)."""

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


class TestGateway:
    def test_gateway_importable(self):
        from app.gateway import AIGateway
        gateway = AIGateway()
        assert gateway is not None


class TestRAGService:
    def test_rag_importable(self):
        from app.rag import RAGService
        rag = RAGService()
        assert rag is not None


class TestAgentService:
    def test_agents_importable(self):
        from app.agents import AgentService
        agents = AgentService()
        assert agents is not None


class TestModelRouter:
    def test_router_importable(self):
        from app.model_router import ModelRouter
        router = ModelRouter()
        assert router is not None
