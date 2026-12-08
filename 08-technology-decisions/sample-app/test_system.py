"""Unit tests for Technology Decisions (Day 08)."""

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


class TestDecisionEngine:
    def test_engine_importable(self):
        from app.decision_engine import DecisionEngine
        engine = DecisionEngine()
        assert engine is not None


class TestADRManager:
    def test_adr_manager_importable(self):
        from app.adr_manager import ADRManager
        mgr = ADRManager()
        assert mgr is not None


class TestBuildBuyAnalyzer:
    def test_analyzer_importable(self):
        from app.build_buy_analyzer import BuildBuyAnalyzer
        analyzer = BuildBuyAnalyzer()
        assert analyzer is not None


class TestConstraintValidator:
    def test_validator_importable(self):
        from app.constraint_validator import ConstraintManager
        mgr = ConstraintManager()
        assert mgr is not None
