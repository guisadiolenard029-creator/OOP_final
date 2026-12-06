"""Unit tests for the ExpenseTracker class."""

import datetime
import unittest

from coincise.budget import Budget
from coincise.expense import RecurringExpense
from coincise.tracker import ExpenseTracker


class TestExpenseTracker(unittest.TestCase):
    """Unit tests for ExpenseTracker based on the test plan."""

    def setUp(self):
        """Set up a tracker with sample food and school expenses."""
        self.tracker = ExpenseTracker("Kissaia")
        self.e1 = self.tracker.add_expense(datetime.date(2026, 11, 2), 120, "food")
        self.e2 = self.tracker.add_expense(datetime.date(2026, 11, 3), 80, "food")
        self.e3 = self.tracker.add_expense(datetime.date(2026, 10, 5), 350, "school")

    def test_empty_tracker(self):
        """Verify length is 0, top spending is None, and category averages are empty on a new tracker."""
        t = ExpenseTracker("Kissaia")
        self.assertEqual(len(t), 0)
        self.assertIsNone(t.top_spending())
        self.assertEqual(t.average_per_category(), {})

    def test_length_after_adding(self):
        """Verify length is 3 after adding the three sample expenses."""
        self.assertEqual(len(self.tracker), 3)

    def test_add_recurring_expense(self):
        """Verify adding an expense with a frequency creates a RecurringExpense."""
        t = ExpenseTracker("Kissaia")
        exp = t.add_expense(datetime.date(2026, 11, 1), 500, "utilities", frequency="monthly")
        self.assertIsInstance(exp, RecurringExpense)

    def test_get_expenses_copy(self):
        """Verify clearing the list returned by get_expenses() does not clear internal expenses."""
        items = self.tracker.get_expenses()
        items.clear()
        self.assertEqual(len(self.tracker), 3)

    def test_total_by_category(self):
        """Verify total spending per category matches expected amounts."""
        self.assertEqual(self.tracker.total_by_category(), {"food": 200, "school": 350})

    def test_monthly_summary(self):
        """Verify monthly_summary(2026, 11) returns only November food spending."""
        self.assertEqual(self.tracker.monthly_summary(2026, 11), {"food": 200})

    def test_top_spending(self):
        """Verify top_spending() returns the highest expense."""
        self.assertEqual(self.tracker.top_spending(), self.e3)

    def test_check_budget_overall(self):
        """Verify check_budget() with an overall budget reports spent, remaining, and over status."""
        res = self.tracker.check_budget(Budget(1000))
        self.assertEqual(res["spent"], 550)
        self.assertEqual(res["remaining"], 450)
        self.assertFalse(res["is_over"])

    def test_check_budget_category(self):
        """Verify check_budget() for a specific category detects when over limit."""
        res = self.tracker.check_budget(Budget(150, "food"))
        self.assertEqual(res["spent"], 200)
        self.assertEqual(res["remaining"], -50)
        self.assertTrue(res["is_over"])

    def test_check_budget_invalid(self):
        """Verify check_budget() raises TypeError when given a non-Budget argument."""
        with self.assertRaises(TypeError):
            self.tracker.check_budget(500)

    def test_empty_owner(self):
        """Verify creating an ExpenseTracker with an empty owner raises ValueError."""
        with self.assertRaises(ValueError):
            ExpenseTracker("")

    def test_average_per_category(self):
        """Verify average_per_category() returns the expected per-category averages."""
        self.assertEqual(self.tracker.average_per_category(), {"food": 100, "school": 350})

    def test_daily_average(self):
        """Verify daily_average() computes the Monday-to-Sunday weekly average divided by 7."""
        self.assertAlmostEqual(self.tracker.daily_average(datetime.date(2026, 11, 5)), 200 / 7)

    def test_daily_average_no_expenses(self):
        """Verify daily_average() returns 0 for a week with no expenses."""
        self.assertEqual(self.tracker.daily_average(datetime.date(2026, 11, 20)), 0)

    def test_daily_average_invalid_date(self):
        """Verify daily_average() raises TypeError when passed a string instead of a date."""
        with self.assertRaises(TypeError):
            self.tracker.daily_average("2026-11-05")


if __name__ == "__main__":
    unittest.main()
