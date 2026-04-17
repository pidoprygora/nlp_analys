"""Utilities for loading input text from different sources."""

from __future__ import annotations

from pathlib import Path


def validate_text(text: str) -> str:
    """
    Validate raw text input and return a stripped string.

    Raises:
        TypeError: If text is not a string.
        ValueError: If text is empty after trimming.
    """
    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    normalized = text.strip()
    if not normalized:
        raise ValueError("Input text is empty.")
    return normalized


def load_text_from_file(file_path: str | Path) -> str:
    """
    Load text from a file path and validate it.

    Args:
        file_path: Path to a UTF-8 text file.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    text = path.read_text(encoding="utf-8")
    return validate_text(text)


def load_text_from_string(text: str) -> str:
    """Validate and return text provided directly as a string input."""
    return validate_text(text)
