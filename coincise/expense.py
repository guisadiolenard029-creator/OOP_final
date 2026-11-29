"""Expense records: a plain expense and an expense that repeats."""

import datetime

from coincise.validation import check_positive_number, check_text

VALID_FREQUENCIES = ("weekly", "monthly")


class Expense:
    """One spending record: when, how much, what for, and an optional note."""

    def __init__(self, date, amount, category, note=""):
        """Create an expense. The amount must be a number greater than zero."""
        if not isinstance(date, datetime.date):
            raise TypeError("date must be a datetime.date.")
        if not isinstance(note, str):
            raise TypeError("note must be text.")
        self._date = date
        self._amount = check_positive_number(amount, "amount")
        self._category = check_text(category, "category")
        self._note = note

    def get_date(self):
        """Return the date of the expense."""
        return self._date

    def get_amount(self):
        """Return the amount of the expense."""
        return self._amount

    def get_category(self):
        """Return the category of the expense."""
        return self._category

    def get_note(self):
        """Return the note of the expense."""
        return self._note

    def set_amount(self, value):
        """Change the amount. The new value must be a number greater than zero."""
        self._amount = check_positive_number(value, "amount")

    def describe(self):
        """Return a readable one-line description of the expense."""
        parts = [str(self._date), f"\u20b1{self._amount:.2f}", self._category]
        if self._note:
            parts.append(self._note)
        return " | ".join(parts)

    def _key(self):
        """Return the values that decide whether two expenses are equal."""
        return (self._date, self._amount, self._category, self._note)

    def __repr__(self):
        """Return text that shows exactly how to rebuild this expense."""
        return (f"Expense(date={self._date!r}, amount={self._amount!r}, "
                f"category={self._category!r}, note={self._note!r})")

    def __lt__(self, other):
        """Compare two expenses by amount, so expenses can be sorted."""
        if not isinstance(other, Expense):
            return NotImplemented
        return self._amount < other.get_amount()

    def __eq__(self, other):
        """Two expenses are equal when they are the same kind and hold the same values."""
        if type(self) is not type(other):
            return NotImplemented
        return self._key() == other._key()


class RecurringExpense(Expense):
    """An expense that repeats, such as a weekly allowance or a monthly subscription."""

    def __init__(self, date, amount, category, note="", frequency="monthly"):
        """Create a repeating expense. The frequency is 'weekly' or 'monthly'."""
        super().__init__(date, amount, category, note)
        if frequency not in VALID_FREQUENCIES:
            raise ValueError("frequency must be 'weekly' or 'monthly'.")
        self._frequency = frequency

    def get_frequency(self):
        """Return how often the expense repeats."""
        return self._frequency

    def describe(self):
        """Return the normal description plus how often it repeats."""
        return f"{super().describe()} | repeats {self._frequency}"

    def _key(self):
        """Add the frequency to the values that decide equality."""
        return super()._key() + (self._frequency,)

    def __repr__(self):
        """Return text that shows exactly how to rebuild this repeating expense."""
        return (f"RecurringExpense(date={self._date!r}, amount={self._amount!r}, "
                f"category={self._category!r}, note={self._note!r}, "
                f"frequency={self._frequency!r})")
