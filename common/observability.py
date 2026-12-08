"""Simple metrics collector for observability."""

import time
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


class MetricsCollector:
    """Collects request and query metrics."""

    def __init__(self):
        self._request_count = 0
        self._success_count = 0
        self._failure_count = 0
        self._total_latency = 0.0
        self._start_time = time.time()

    def record_request_latency(self, latency_seconds: float) -> None:
        """Record a request latency observation."""
        self._request_count += 1
        self._total_latency += latency_seconds

    def record_successful_query(self) -> None:
        """Record a successful query."""
        self._success_count += 1

    def record_failed_query(self) -> None:
        """Record a failed query."""
        self._failure_count += 1

    def get_summary(self) -> Dict[str, Any]:
        """Return metrics summary."""
        avg_latency = self._total_latency / self._request_count if self._request_count else 0.0
        uptime = time.time() - self._start_time
        return {
            "request_count": self._request_count,
            "success_count": self._success_count,
            "failure_count": self._failure_count,
            "avg_latency_seconds": round(avg_latency, 4),
            "uptime_seconds": round(uptime, 2),
            "error_rate": round(self._failure_count / max(self._request_count, 1), 4),
        }
