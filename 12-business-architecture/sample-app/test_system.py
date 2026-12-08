"""Unit tests for AI Business Architecture (Day 12)."""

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


class TestPortfolio:
    def test_portfolio_importable(self):
        from app.portfolio import Portfolio
        portfolio = Portfolio()
        assert portfolio is not None


class TestCostModel:
    def test_cost_model_importable(self):
        from app.cost_model import CostModel
        cm = CostModel()
        assert cm is not None


class TestADR:
    def test_adr_importable(self):
        from app.adr import ADRManager
        mgr = ADRManager()
        assert mgr is not None


class TestTradeOff:
    def test_trade_off_importable(self):
        from app.trade_off import TradeOffAnalyzer
        analyzer = TradeOffAnalyzer()
        assert analyzer is not None
