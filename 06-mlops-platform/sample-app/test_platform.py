"""Unit tests for MLOps Platform (Day 06)."""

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


class TestExperimentTracker:
    def test_tracker_importable(self):
        from app.experiment import ExperimentTracker
        tracker = ExperimentTracker()
        assert tracker is not None


class TestModelRegistry:
    def test_registry_importable(self):
        from app.registry import ModelRegistry
        registry = ModelRegistry()
        assert registry is not None


class TestEvaluationPipeline:
    def test_evaluator_importable(self):
        from app.evaluation import EvaluationPipeline
        evaluator = EvaluationPipeline()
        assert evaluator is not None


class TestDeploymentEngine:
    def test_deployer_importable(self):
        from app.deployment import DeploymentEngine
        deployer = DeploymentEngine()
        assert deployer is not None


class TestMonitor:
    def test_monitor_importable(self):
        from app.monitoring import Monitor
        monitor = Monitor()
        assert monitor is not None
