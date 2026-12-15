"""Unit tests for src.health_check."""

import unittest

from src.health_check import summarize_health


class TestHealthCheck(unittest.TestCase):
    def test_all_healthy(self) -> None:
        result = summarize_health({"db": True, "cache": True})
        self.assertEqual(result, {"status": "healthy", "total": 2, "failed": []})

    def test_degraded_reports_failed_components(self) -> None:
        result = summarize_health({"db": True, "queue": False, "auth": False})
        self.assertEqual(
            result,
            {"status": "degraded", "total": 3, "failed": ["auth", "queue"]},
        )

    def test_empty_checks_returns_unknown(self) -> None:
        result = summarize_health({})
        self.assertEqual(result, {"status": "unknown", "total": 0, "failed": []})


if __name__ == "__main__":
    unittest.main()
