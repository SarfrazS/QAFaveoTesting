"""Minimal service health evaluation helper."""

from collections.abc import Mapping


def summarize_health(checks: Mapping[str, bool]) -> dict[str, object]:
    """Summarize component health checks into an overall status payload."""
    if not checks:
        return {"status": "unknown", "total": 0, "failed": []}

    failed = sorted(name for name, ok in checks.items() if not ok)
    status = "healthy" if not failed else "degraded"
    return {
        "status": status,
        "total": len(checks),
        "failed": failed,
    }
