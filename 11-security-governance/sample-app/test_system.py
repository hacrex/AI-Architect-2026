"""Unit tests for AI Security & Governance (Day 11)."""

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


class TestPromptGuard:
    def test_guard_importable(self):
        from app.prompt_guard import PromptGuard
        guard = PromptGuard()
        assert guard is not None


class TestAuth:
    def test_auth_importable(self):
        from app.auth import Authenticator
        auth = Authenticator()
        assert auth is not None


class TestAuditLogger:
    def test_audit_importable(self):
        from app.audit_logger import AuditLogger
        audit = AuditLogger()
        assert audit is not None


class TestCompliance:
    def test_compliance_importable(self):
        from app.compliance import ComplianceChecker
        cc = ComplianceChecker()
        assert cc is not None


class TestRiskEngine:
    def test_risk_importable(self):
        from app.risk_engine import RiskEngine
        re = RiskEngine()
        assert re is not None
