"""Unit tests for src.rmm_windows (Issue #6)."""

import unittest

from src.rmm_windows import (
    normalize_windows_updates_json,
    supports_remote_access,
    validate_rmm_config,
)


class TestRmmWindows(unittest.TestCase):
    def test_remote_access_support_for_windows(self) -> None:
        self.assertTrue(supports_remote_access("windows", "mesh"))
        self.assertTrue(supports_remote_access("windows", "anydesk"))
        self.assertFalse(supports_remote_access("windows", "teamviewer"))
        self.assertFalse(supports_remote_access("windows", "zoho"))
        self.assertTrue(
            supports_remote_access(
                "windows",
                "zoho",
                zoho_windows_url="https://assist.zoho.com/download?file_type=msi",
            )
        )

    def test_normalize_single_windows_update_object(self) -> None:
        raw = '{"Title":"2026-12 Cumulative Update","IsSecurity":true,"Severity":"critical"}'
        updates = normalize_windows_updates_json(raw)
        self.assertEqual(len(updates), 1)
        self.assertEqual(updates[0]["Title"], "2026-12 Cumulative Update")

    def test_normalize_windows_update_array_and_empty(self) -> None:
        self.assertEqual(normalize_windows_updates_json(""), [])
        self.assertEqual(normalize_windows_updates_json("[]"), [])
        raw = '[{"Title":"Update A"},{"Title":"Update B"}]'
        self.assertEqual(len(normalize_windows_updates_json(raw)), 2)

    def test_validate_rmm_config(self) -> None:
        valid = {
            "server_url": "https://helpdesk.example.com",
            "register_path": "/rmm/api/register",
            "status_path": "/rmm/api/devices/{uuid}/status",
            "heartbeat_path": "/rmm/api/heartbeat",
        }
        self.assertEqual(validate_rmm_config(valid), [])
        self.assertIn("server_url", validate_rmm_config({"register_path": "/rmm/api/register"}))


if __name__ == "__main__":
    unittest.main()
