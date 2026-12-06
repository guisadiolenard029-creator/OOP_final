# coincise

coincise is a small Python library that helps students summarize their daily expenses by category and by month.

## Overview

Record what you spend, then let coincise do the math:

- Total spending per category
- Monthly summary per category
- Average amount per expense in each category
- Daily average for a Monday-to-Sunday week
- Highest single expense
- Budget check, for all spending or for one category
- Repeating expenses, labeled `weekly` or `monthly`

It needs Python 3.9 or newer and uses only the standard library.

## Installation

coincise is not on PyPI yet. For now, install it from GitHub:

```bash
pip install git+https://github.com/guisadiolenard029-creator/OOP_final.git
```

## Usage

```python
import datetime

from coincise import Budget, ExpenseTracker

tracker = ExpenseTracker("Juan")
tracker.add_expense(datetime.date(2026, 11, 2), 120, "Food", "lunch")
tracker.add_expense(datetime.date(2026, 11, 3), 80, "Food")
tracker.add_expense(datetime.date(2026, 11, 4), 500, "Internet", frequency="monthly")

print(tracker.total_by_category())
print(tracker.monthly_summary(2026, 11))
print(tracker.average_per_category())
print(round(tracker.daily_average(datetime.date(2026, 11, 4)), 2))
print(tracker.top_spending().describe())
print(tracker.check_budget(Budget(150, "Food")))
```

Output:

```text
{'Food': 200, 'Internet': 500}
{'Food': 200, 'Internet': 500}
{'Food': 100.0, 'Internet': 500.0}
100.0
2026-11-04 | ₱500.00 | Internet | repeats monthly
{'spent': 200, 'remaining': -50, 'is_over': True}
```

A `RecurringExpense` is only labeled as repeating. coincise does not add it again by itself.

## Classes

| Class | What it does |
|---|---|
| `Expense` | One spending record: date, amount, category, and an optional note |
| `RecurringExpense` | An `Expense` that also has a frequency |
| `Budget` | A spending limit, for everything or for one category |
| `ExpenseTracker` | Keeps the expenses and summarizes them |

## Demo and tests

Clone the repository, then run these inside its folder:

```bash
python demo.py
python -m unittest -v
```

## Contributors

Group DS2A-G5, 1OBJPROG

| Name | GitHub |
|---|---|
| Guisadio Lenard Vincent G. (leader) | [@guisadiolenard029-creator](https://github.com/guisadiolenard029-creator) |
| Cameros Charry Lyn D. | [@Charrylynn26](https://github.com/Charrylynn26) |
| Caralde Kissaia Mari L. | [@kimiurk](https://github.com/kimiurk) |
| Jabanes Dean Andre B. | [@jabanesdean22](https://github.com/jabanesdean22) |
| Macalam Ryan C. | [@macalamryan3-ux](https://github.com/macalamryan3-ux) |

## License

MIT. See [LICENSE](LICENSE).
