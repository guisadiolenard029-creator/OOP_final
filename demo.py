"""Demo: a student tracks spending with coincise.

Run from the repository root:  python demo.py
"""

import datetime

from coincise import Budget, ExpenseTracker

# (date, amount, category, note, frequency); None means a one-time expense.
SAMPLE_EXPENSES = (
    (datetime.date(2026, 11, 2), 120, "food", "lunch", None),
    (datetime.date(2026, 11, 3), 45.50, "transport", "jeepney", None),
    (datetime.date(2026, 11, 5), 350, "school", "printing", None),
    (datetime.date(2026, 11, 9), 80, "food", "dinner", None),
    (datetime.date(2026, 11, 1), 199, "subscription", "music app", "monthly"),
    (datetime.date(2026, 11, 4), 500, "allowance", "weekly savings", "weekly"),
)


def peso(amount):
    """Format a number as pesos, for example -50 becomes -₱50.00."""
    sign = "-" if amount < 0 else ""
    return f"{sign}₱{abs(amount):,.2f}"


def build_tracker():
    """Return a tracker filled with the sample expenses."""
    tracker = ExpenseTracker("Student")
    for date, amount, category, note, frequency in SAMPLE_EXPENSES:
        tracker.add_expense(date, amount, category, note, frequency)
    return tracker


def print_amounts(title, amounts):
    """Print a title followed by one line per category."""
    print(f"\n{title}:")
    for category, amount in amounts.items():
        print(f"  {category}: {peso(amount)}")


def show_expenses(tracker):
    """List every expense; recurring ones describe themselves differently."""
    print(f"Expenses recorded: {len(tracker)}")
    print("\nAll expenses:")
    for expense in tracker.get_expenses():
        print(f"  {expense.describe()}")


def show_summaries(tracker):
    """Show totals, the monthly breakdown and the biggest expense."""
    print_amounts("Total per category", tracker.total_by_category())
    print_amounts("November 2026 by category", tracker.monthly_summary(2026, 11))
    print(f"\nBiggest expense: {tracker.top_spending().describe()}")


def show_statistics(tracker):
    """Show the two averages."""
    print_amounts("Average per expense, by category",
                  tracker.average_per_category())
    day = datetime.date(2026, 11, 5)
    monday = day - datetime.timedelta(days=day.weekday())
    sunday = monday + datetime.timedelta(days=6)
    print(f"\nDaily average, {monday} to {sunday}: "
          f"{peso(tracker.daily_average(day))}")


def show_budgets(tracker):
    """Check an overall budget and a food budget."""
    print("\nBudget checks:")
    for label, budget in (("Overall", Budget(1500)),
                          ("Food", Budget(150, "food"))):
        result = tracker.check_budget(budget)
        status = "OVER" if result["is_over"] else "within budget"
        print(f"  {label} {peso(budget.get_limit())}: "
              f"spent {peso(result['spent'])}, "
              f"remaining {peso(result['remaining'])} ({status})")


def show_comparisons(tracker):
    """Compare two expenses using the dunder methods."""
    expenses = tracker.get_expenses()
    lunch, printing = expenses[0], expenses[2]
    print(f"\nIs lunch cheaper than printing? {lunch < printing}")
    print(f"Is lunch equal to printing? {lunch == printing}")
    print(f"repr of an expense: {lunch!r}")


def main():
    """Run every part of the demo in order."""
    tracker = build_tracker()
    show_expenses(tracker)
    show_summaries(tracker)
    show_statistics(tracker)
    show_budgets(tracker)
    show_comparisons(tracker)


if __name__ == "__main__":
    main()
