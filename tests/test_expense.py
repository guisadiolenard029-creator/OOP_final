import unittest
import datetime

from coincise.expense import Expense


class TestExpense(unittest.TestCase):
    """Test cases for the Expense class."""

    def setUp(self):
        """Set up a sample expense for testing."""
        self.date = datetime.date(2026, 11, 23)
        self.expense = Expense(
            self.date,
            150,
            "Food",
            "Lunch"
        )

    # Test 1: Create expense with correct details
    def test_create_expense(self):
        """Test creating an expense with valid details."""
        self.assertEqual(self.expense.get_date(), self.date)
        self.assertEqual(self.expense.get_amount(), 150)
        self.assertEqual(self.expense.get_category(), "Food")
        self.assertEqual(self.expense.get_note(), "Lunch")

    # Test 2: Describe expense with a note
    def test_describe_with_note(self):
        """Test expense description with a note."""
        result = self.expense.describe()

        self.assertIn("2026-11-23", result)
        self.assertIn("150.00", result)
        self.assertIn("Food", result)
        self.assertIn("Lunch", result)

    # Test 3: Describe expense without a note
    def test_describe_without_note(self):
        """Test expense description without a note."""
        expense = Expense(
            self.date,
            100,
            "Transportation"
        )

        result = expense.describe()

        self.assertEqual(
            result,
            "2026-11-23 | ₱100.00 | Transportation"
        )

    # Test 4: Update amount
    def test_update_amount(self):
        """Test updating the expense amount."""
        self.expense.set_amount(200)

        self.assertEqual(self.expense.get_amount(), 200)

    # Test 5: Reject zero amount
    def test_reject_zero_amount(self):
        """Test that zero amounts raise ValueError."""
        with self.assertRaises(ValueError):
            self.expense.set_amount(0)

    # Test 6: Reject negative amount
    def test_reject_negative_amount(self):
        """Test that negative amounts raise ValueError."""
        with self.assertRaises(ValueError):
            self.expense.set_amount(-50)

    # Test 7: Reject text amount
    def test_reject_text_amount(self):
        """Test that text amounts raise TypeError."""
        with self.assertRaises(TypeError):
            Expense(self.date, "150", "Food")

    # Test 8: Reject empty category
    def test_reject_empty_category(self):
        """Test that an empty category raises ValueError."""
        with self.assertRaises(ValueError):
            Expense(self.date, 150, "")

    # Test 9: Reject plain text date
    def test_reject_text_date(self):
        """Test that a plain text date raises TypeError."""
        with self.assertRaises(TypeError):
            Expense("2026-11-23", 150, "Food")

    # Additional test: Compare expenses
    def test_expense_comparison(self):
        """Test comparing expenses by amount."""
        another = Expense(self.date, 200, "Shopping")

        self.assertLess(self.expense, another)

    # Additional test: Check equality
    def test_expense_equality(self):
        """Test equality between expenses with the same details."""
        another = Expense(
            self.date,
            150,
            "Food",
            "Lunch"
        )

        self.assertEqual(self.expense, another)


if __name__ == "__main__":
    unittest.main()
