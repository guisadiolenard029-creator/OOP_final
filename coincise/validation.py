"""Small input checks shared by the coincise classes."""


def check_positive_number(value, name):
    """Return value if it is a number greater than zero, otherwise raise an error."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number.")
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero.")
    return value


def check_text(value, name):
    """Return value (without extra spaces) if it is non-empty text, otherwise raise an error."""
    if not isinstance(value, str):
        raise TypeError(f"{name} must be text.")
    if not value.strip():
        raise ValueError(f"{name} cannot be empty.")
    return value.strip()
