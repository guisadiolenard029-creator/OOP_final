import unittest
from datetime import date

from coincise.expense import Expense, RecurringExpense


class TestRecurringExpense(unittest.TestCase):
    """Test the behavior of recurring expenses."""

    def setUp(self):
        """Set up the date used by the recurring expense tests."""
        self.test_date = date(2026, 12, 4)

    def test_create_weekly_recurring_expense(self):
        """Check that a recurring expense can use weekly frequency."""
        expense = RecurringExpense(
            self.test_date, 500, "Food", "Groceries", "weekly"
        )
        self.assertEqual(expense.get_frequency(), "weekly")

    def test_default_frequency_is_monthly(self):
        """Check that monthly is the default recurring frequency."""
        expense = RecurringExpense(
            self.test_date, 500, "Food", "Groceries"
        )
        self.assertEqual(expense.get_frequency(), "monthly")

    def test_invalid_frequency_raises_value_error(self):
        """Check that an unsupported frequency raises ValueError."""
        with self.assertRaises(ValueError):
            RecurringExpense(
                self.test_date, 500, "Food", "Groceries", "daily"
            )

    def test_describe_weekly_recurring_expense(self):
        """Check that a weekly expense description ends with repeats weekly."""
        expense = RecurringExpense(
            self.test_date, 500, "Food", "Groceries", "weekly"
        )
        self.assertTrue(
            expense.describe().endswith("repeats weekly")
        )

    def test_recurring_expense_inherits_expense(self):
        """Check that RecurringExpense inherits from Expense."""
        expense = RecurringExpense(
            self.test_date, 500, "Food", "Groceries", "weekly"
        )
        self.assertIsInstance(expense, Expense)

    def test_negative_amount_raises_value_error(self):
        """Check that a negative expense amount raises ValueError."""
        with self.assertRaises(ValueError):
            RecurringExpense(
                self.test_date, -500, "Food", "Groceries", "weekly"
            )

    def test_different_frequency_not_equal(self):
        """Check that recurring expenses with different frequencies are unequal."""
        expense1 = RecurringExpense(
            self.test_date, 500, "Food", "Groceries", "weekly"
        )
        expense2 = RecurringExpense(
            self.test_date, 500, "Food", "Groceries", "monthly"
        )
        self.assertNotEqual(expense1, expense2)

    def test_plain_and_recurring_expense_not_equal(self):
        """Check that a plain expense and recurring expense are unequal."""
        plain_expense = Expense(
            self.test_date, 500, "Food", "Groceries"
        )
        recurring_expense = RecurringExpense(
            self.test_date, 500, "Food", "Groceries", "weekly"
        )
        self.assertNotEqual(plain_expense, recurring_expense)


if __name__ == "__main__":
    unittest.main()
