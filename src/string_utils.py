"""Simple string formatting and normalization utilities."""

import re


def slugify(text: str) -> str:
    """Convert text into a lowercase URL-friendly slug."""
    normalized = re.sub(r"[^a-zA-Z0-9\s_-]", "", text).strip().lower()
    return re.sub(r"[\s_-]+", "-", normalized)


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate text to at most max_length characters, appending suffix if shortened."""
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(text) <= max_length:
        return text
    if max_length <= len(suffix):
        return suffix[:max_length]
    return text[: max_length - len(suffix)] + suffix
