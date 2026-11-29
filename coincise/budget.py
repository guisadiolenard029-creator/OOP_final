"""Budget: a spending limit, for everything or for one category."""

from coincise.validation import check_positive_number, check_text


class Budget:
    """A spending limit. If category is None, the limit covers all spending."""

    def __init__(self, limit, category=None):
        """Create a budget. The limit must be a number greater than zero."""
        self._limit = check_positive_number(limit, "limit")
        self._category = None if category is None else check_text(category, "category")

    def get_limit(self):
        """Return the spending limit."""
        return self._limit

    def get_category(self):
        """Return the category this budget covers, or None for all spending."""
        return self._category

    def set_limit(self, value):
        """Change the limit. The new value must be a number greater than zero."""
        self._limit = check_positive_number(value, "limit")

    def is_over(self, total):
        """Return True if the total spent is more than the limit."""
        return total > self._limit

    def remaining(self, total):
        """Return how much is left of the limit (negative if over)."""
        return self._limit - total

    def __repr__(self):
        """Return text that shows exactly how to rebuild this budget."""
        return f"Budget(limit={self._limit!r}, category={self._category!r})"
