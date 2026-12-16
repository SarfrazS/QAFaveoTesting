"""Windows RMM compatibility and payload normalization helpers (Issue #6)."""

from __future__ import annotations

import json
from typing import Any

_SUPPORTED_PLATFORMS: dict[str, set[str]] = {
    "mesh": {"linux", "darwin", "mac", "windows"},
    "anydesk": {"linux", "windows"},
    "teamviewer": {"linux"},
}


def supports_remote_access(
    platform: str,
    provider: str,
    zoho_windows_url: str = "",
) -> bool:
    """Return True when the remote-access provider is supported on the given platform."""
    norm_platform = platform.strip().lower()
    norm_provider = provider.strip().lower()

    if norm_provider == "zoho":
        if norm_platform == "linux":
            return True
        return norm_platform == "windows" and bool(zoho_windows_url.strip())

    allowed = _SUPPORTED_PLATFORMS.get(norm_provider)
    return allowed is not None and norm_platform in allowed


def normalize_windows_updates_json(raw_json: str) -> list[dict[str, Any]]:
    """Normalize PowerShell ConvertTo-Json output into a list of update objects.

    PowerShell 5.1 emits a single JSON object instead of a 1-element array when
    Windows Update Search() returns exactly one pending update.
    """
    text = raw_json.strip()
    if not text or text == "[]":
        return []

    parsed = json.loads(text)
    if isinstance(parsed, dict):
        return [parsed]
    if isinstance(parsed, list):
        return [item for item in parsed if isinstance(item, dict)]
    raise ValueError("Expected JSON object or array from Windows Update output")


def validate_rmm_config(config: dict[str, Any]) -> list[str]:
    """Validate required fields in a Windows rmm-config.json payload."""
    required = ("server_url", "register_path", "status_path", "heartbeat_path")
    missing = [key for key in required if not str(config.get(key, "")).strip()]

    server_url = str(config.get("server_url", "")).strip()
    if server_url and not (server_url.startswith("https://") or server_url.startswith("http://")):
        missing.append("server_url (must start with http:// or https://)")
    return missing
