"""Unit tests for src.string_utils."""

import unittest

from src.string_utils import slugify, truncate


class TestStringUtils(unittest.TestCase):
    def test_slugify(self) -> None:
        self.assertEqual(slugify("Hello, Faveo QA!"), "hello-faveo-qa")
        self.assertEqual(slugify("  Multiple   Spaces__Here "), "multiple-spaces-here")

    def test_truncate_within_limit(self) -> None:
        self.assertEqual(truncate("short", 10), "short")

    def test_truncate_exceeding_limit(self) -> None:
        self.assertEqual(truncate("Hello World", 8), "Hello...")

    def test_truncate_negative_limit_raises(self) -> None:
        with self.assertRaises(ValueError):
            truncate("abc", -1)


if __name__ == "__main__":
    unittest.main()
