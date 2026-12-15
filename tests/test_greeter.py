"""Unit tests for src.greeter."""

import unittest

from src.greeter import greet


class TestGreeter(unittest.TestCase):
    def test_casual_greeting(self) -> None:
        self.assertEqual(greet("Sarfraz"), "Hello, Sarfraz!")

    def test_formal_greeting(self) -> None:
        self.assertEqual(greet("  Sarfraz  ", formal=True), "Good day, Sarfraz.")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            greet("   ")


if __name__ == "__main__":
    unittest.main()
