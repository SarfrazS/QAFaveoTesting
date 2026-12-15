"""Unit tests for src.math_utils."""

import unittest

from src.math_utils import add, clamp, divide, multiply, subtract


class TestMathUtils(unittest.TestCase):
    def test_basic_operations(self) -> None:
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(multiply(3, 5), 15)
        self.assertEqual(divide(8, 2), 4)

    def test_divide_by_zero_raises(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_clamp(self) -> None:
        self.assertEqual(clamp(5, 0, 10), 5)
        self.assertEqual(clamp(-3, 0, 10), 0)
        self.assertEqual(clamp(42, 0, 10), 10)

    def test_clamp_invalid_bounds_raises(self) -> None:
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)


if __name__ == "__main__":
    unittest.main()
