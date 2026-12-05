"""ExpenseTracker: keeps all expenses and summarizes them."""

import datetime

from coincise.budget import Budget
from coincise.expense import Expense, RecurringExpense
from coincise.validation import check_text


class ExpenseTracker:
    """Holds one person's expenses. It creates the Expense objects itself."""

    def __init__(self, owner):
        """Create an empty tracker for the given owner."""
        self._owner = check_text(owner, "owner")
        self._expenses = []

    def get_owner(self):
        """Return the name of the tracker's owner."""
        return self._owner

    def get_expenses(self):
        """Return a copy of the expense list, so outside code cannot change the original."""
        return list(self._expenses)

    def add_expense(self, date, amount, category, note="", frequency=None):
        """Create an expense and store it. Give a frequency to make it a repeating one."""
        if frequency is None:
            expense = Expense(date, amount, category, note)
        else:
            expense = RecurringExpense(date, amount, category, note, frequency)
        self._expenses.append(expense)
        return expense

    def total_by_category(self):
        """Return a dictionary of category -> total spent."""
        totals = {}
        for expense in self._expenses:
            category = expense.get_category()
            totals[category] = totals.get(category, 0) + expense.get_amount()
        return totals

    def monthly_summary(self, year, month):
        """Return a dictionary of category -> total spent, for one year and month."""
        summary = {}
        for expense in self._expenses:
            spent_on = expense.get_date()
            if spent_on.year == year and spent_on.month == month:
                category = expense.get_category()
                summary[category] = summary.get(category, 0) + expense.get_amount()
        return summary

    def average_per_category(self):
        """Return a dictionary of category -> average amount per expense."""
        counts = {}
        for expense in self._expenses:
            category = expense.get_category()
            counts[category] = counts.get(category, 0) + 1
        totals = self.total_by_category()
        return {category: totals[category] / counts[category] for category in totals}

    def daily_average(self, day):
        """Return the total of day's Monday-to-Sunday week, divided by 7."""
        if not isinstance(day, datetime.date):
            raise TypeError("day must be a datetime.date.")
        monday = day.toordinal() - day.weekday()
        sunday = monday + 6
        total = 0
        for expense in self._expenses:
            if monday <= expense.get_date().toordinal() <= sunday:
                total += expense.get_amount()
        return total / 7

    def top_spending(self):
        """Return the highest single expense, or None if there are no expenses."""
        return max(self._expenses) if self._expenses else None

    def check_budget(self, budget):
        """Compare spending with a budget. The budget is only borrowed, not stored."""
        if not isinstance(budget, Budget):
            raise TypeError("budget must be a Budget.")
        totals = self.total_by_category()
        if budget.get_category() is None:
            spent = sum(totals.values())
        else:
            spent = totals.get(budget.get_category(), 0)
        return {
            "spent": spent,
            "remaining": budget.remaining(spent),
            "is_over": budget.is_over(spent),
        }

    def __len__(self):
        """Return how many expenses are recorded, so len(tracker) works."""
        return len(self._expenses)
