# coincise

coincise is a small Python library that helps students summarize their daily expenses by category and by month.

## Overview

Students often lose track of where their allowance goes. coincise lets you record each expense once, then answers the usual questions for you.

| You want to know | Method | You get |
|---|---|---|
| How much did I spend on each category? | `total_by_category()` | totals per category |
| What did I spend in a given month? | `monthly_summary(year, month)` | totals per category for that month |
| What does a typical expense cost? | `average_per_category()` | average per expense in each category |
| How much do I spend per day this week? | `daily_average(day)` | total of that Monday-to-Sunday week divided by 7 |
| What was my biggest expense? | `top_spending()` | the highest `Expense` (or `None` if empty) |
| Am I over my budget? | `check_budget(budget)` | `spent`, `remaining`, and `is_over` |
| Which expenses repeat? | `RecurringExpense` | an expense labeled `weekly` or `monthly` |

Good to know:

- Bad input is rejected early: a wrong type raises `TypeError`, a bad value raises `ValueError`.
- Categories are case-sensitive, so `food` and `Food` are two categories. Pick one spelling.
- It needs Python 3.9 or newer and uses only the standard library.

## Installation

Install it from PyPI:

```bash
pip install coincise
```

To install the latest code from GitHub instead:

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

## How the classes fit together

```mermaid
classDiagram
    class Expense {
        -date
        -amount
        -category
        -note
        +get_date()
        +get_amount()
        +get_category()
        +get_note()
        +set_amount(amount)
        +describe() str
    }
    class RecurringExpense {
        -frequency
        +get_frequency()
        +describe() str
    }
    class Budget {
        -limit
        -category
        +get_limit()
        +get_category()
        +set_limit(limit)
        +is_over(total) bool
        +remaining(total)
    }
    class ExpenseTracker {
        -owner
        -expenses
        +get_owner()
        +get_expenses()
        +add_expense(date, amount, category, note, frequency)
        +total_by_category()
        +monthly_summary(year, month)
        +average_per_category()
        +daily_average(day)
        +top_spending()
        +check_budget(budget)
    }
    Expense <|-- RecurringExpense
    ExpenseTracker "1" *-- "many" Expense : keeps
    ExpenseTracker ..> Budget : checks against
```

- **Inheritance:** `RecurringExpense` is an `Expense` with a frequency, and it overrides `describe()` (polymorphism).
- **Composition:** an `ExpenseTracker` holds its `Expense` objects and builds every summary from them.
- **Encapsulation:** attributes start with an underscore and are read through getters.
- **Dunder methods:** `__init__`, `__repr__`, `__lt__`, `__eq__` and `__len__`.

## Example app: Pocket Plan

To show what coincise can do, imagine a small phone app called **Pocket Plan** for students. The app only handles the screens. coincise does all the calculations behind them.

| Screen in the app | What the app calls |
|---|---|
| "Add expense" form | `tracker.add_expense(...)` |
| Home screen: spending per category | `tracker.total_by_category()` |
| "This month" page | `tracker.monthly_summary(year, month)` |
| "Daily spending" card | `tracker.daily_average(today)` |
| "Biggest expense" card | `tracker.top_spending()` |
| Budget bar and "Over budget!" warning | `tracker.check_budget(Budget(1500, "food"))` |
| "Repeating bills" list | `tracker.add_expense(..., frequency="monthly")` |

Pocket Plan is only an idea to show how the library can be used. It is not part of this package.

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
