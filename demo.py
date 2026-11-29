"""Demo: a student tracks one month of spending with coincise."""

import datetime

from coincise import Budget, ExpenseTracker

tracker = ExpenseTracker("Student")

# 1. Add expenses (the tracker creates the Expense objects itself)
tracker.add_expense(datetime.date(2026, 11, 2), 120, "food", "lunch")
tracker.add_expense(datetime.date(2026, 11, 3), 45.50, "transport", "jeepney")
tracker.add_expense(datetime.date(2026, 11, 5), 350, "school", "printing")
tracker.add_expense(datetime.date(2026, 11, 9), 80, "food", "dinner")
tracker.add_expense(datetime.date(2026, 11, 1), 199, "subscription", "music app", "monthly")
tracker.add_expense(datetime.date(2026, 11, 4), 500, "allowance", "weekly savings", "weekly")

print(f"Expenses recorded: {len(tracker)}")

# 2. Each expense describes itself (polymorphism: plain and repeating differ)
print("\nAll expenses:")
for expense in tracker.get_expenses():
    print(" ", expense.describe())

# 3. Totals
print("\nTotal per category:")
for category, total in tracker.total_by_category().items():
    print(f"  {category}: \u20b1{total:.2f}")

print("\nNovember 2026 by category:")
for category, total in tracker.monthly_summary(2026, 11).items():
    print(f"  {category}: \u20b1{total:.2f}")

# 4. Top spending
print(f"\nBiggest expense: {tracker.top_spending().describe()}")

# 5. Budget checks (the tracker only borrows the Budget for one call)
print("\nBudget checks:")
print("  Overall \u20b11500:", tracker.check_budget(Budget(1500)))
print("  Food \u20b1150:   ", tracker.check_budget(Budget(150, "food")))

# 6. Comparing expenses (uses __lt__ and __eq__)
food, school = tracker.get_expenses()[0], tracker.get_expenses()[2]
print(f"\nIs lunch cheaper than printing? {food < school}")
print(f"Is lunch equal to printing? {food == school}")
print(f"repr of an expense: {food!r}")
