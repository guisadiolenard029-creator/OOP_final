"""Tests for the input checks in coincise/validation.py."""

import unittest

from coincise.validation import check_positive_number, check_text


class TestCheckPositiveNumber(unittest.TestCase):
    """Tests for check_positive_number."""

    def test_returns_valid_numbers(self):
        """A number above zero is given back unchanged."""
        self.assertEqual(check_positive_number(50, "amount"), 50)
        self.assertEqual(check_positive_number(45.5, "amount"), 45.5)

    def test_rejects_zero_and_negative(self):
        """Zero and negative numbers raise ValueError."""
        with self.assertRaises(ValueError):
            check_positive_number(0, "amount")
        with self.assertRaises(ValueError):
            check_positive_number(-5, "amount")

    def test_rejects_non_numbers(self):
        """Text and True/False raise TypeError."""
        with self.assertRaises(TypeError):
            check_positive_number("50", "amount")
        with self.assertRaises(TypeError):
            check_positive_number(True, "amount")


class TestCheckText(unittest.TestCase):
    """Tests for check_text."""

    def test_removes_extra_spaces(self):
        """Spaces around the text are removed."""
        self.assertEqual(check_text("  food  ", "category"), "food")

    def test_rejects_empty_text(self):
        """Empty text, or only spaces, raises ValueError."""
        with self.assertRaises(ValueError):
            check_text("", "category")
        with self.assertRaises(ValueError):
            check_text("   ", "category")

    def test_rejects_non_text(self):
        """A number is not text, so it raises TypeError."""
        with self.assertRaises(TypeError):
            check_text(123, "category")


if __name__ == "__main__":
    unittest.main()
