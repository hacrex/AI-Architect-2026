"""Unit tests for LLM Engineering Multi-Agent System (Day 03)."""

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


class TestOrchestrator:
    def test_orchestrator_importable(self):
        from app.orchestrator import Orchestrator
        orch = Orchestrator()
        assert orch is not None


class TestAgents:
    def test_agents_importable(self):
        from app.agents import SupportAgent, BillingAgent, TechAgent
        assert SupportAgent is not None
        assert BillingAgent is not None
        assert TechAgent is not None


class TestTools:
    def test_tools_importable(self):
        from app.tools import SearchDocsTool, LookupOrdersTool, CodeSearchTool
        assert SearchDocsTool is not None
        assert LookupOrdersTool is not None
        assert CodeSearchTool is not None
