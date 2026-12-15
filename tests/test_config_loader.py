"""Unit tests for src.config_loader."""

import tempfile
import unittest
from pathlib import Path

from src.config_loader import load_config


class TestConfigLoader(unittest.TestCase):
    def test_load_example_config(self) -> None:
        example_path = Path(__file__).resolve().parent.parent / "config.example.json"
        config = load_config(example_path)
        self.assertEqual(config["app_name"], "QAFaveoTesting")
        self.assertEqual(config["timeout_seconds"], 30)

    def test_missing_file_raises(self) -> None:
        with self.assertRaises(FileNotFoundError):
            load_config("nonexistent-config.json")

    def test_non_object_json_raises(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad_path = Path(tmpdir) / "bad.json"
            bad_path.write_text("[1, 2, 3]", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_config(bad_path)


if __name__ == "__main__":
    unittest.main()
