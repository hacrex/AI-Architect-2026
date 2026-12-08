"""Shared test fixtures for Day 01 sample app."""

import sys
from pathlib import Path
import pytest
from fastapi.testclient import TestClient

# Ensure repo root is on path for common package
_REPO_ROOT = Path(__file__).resolve().parent.parent.parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from app.main import app  # noqa: E402


@pytest.fixture
def client():
    return TestClient(app)
