"""Simple greeting helper utilities."""


def greet(name: str, formal: bool = False) -> str:
    """Return a greeting message for the given name.

    Raises ValueError if name is empty or whitespace-only.
    """
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name must be a non-empty string")
    if formal:
        return f"Good day, {cleaned}."
    return f"Hello, {cleaned}!"
