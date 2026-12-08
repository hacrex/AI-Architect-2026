"""Unit tests for AI Observability (Day 10)."""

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


class TestMetricsCollector:
    def test_metrics_importable(self):
        from app.metrics import MetricsCollector
        mc = MetricsCollector()
        assert mc is not None


class TestTracer:
    def test_tracer_importable(self):
        from app.tracer import DistributedTracer
        tracer = DistributedTracer()
        assert tracer is not None


class TestSLOManager:
    def test_slo_importable(self):
        from app.slo_manager import SLOManager
        slo = SLOManager()
        assert slo is not None


class TestAlertManager:
    def test_alert_importable(self):
        from app.alert_manager import AlertManager
        am = AlertManager()
        assert am is not None


class TestDriftDetector:
    def test_drift_importable(self):
        from app.drift_detector import DriftDetector
        dd = DriftDetector()
        assert dd is not None
