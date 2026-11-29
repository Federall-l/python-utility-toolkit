"""File handling utilities."""

from pathlib import Path


def get_file_extension(file_path: str) -> str:
    """Return the file extension in lowercase."""
    return Path(file_path).suffix.lower()


def get_file_size(file_path: str) -> int:
    """Return the file size in bytes."""
    return Path(file_path).stat().st_size


def count_lines(file_path: str) -> int:
    """Return the number of lines in a text file."""
    content = Path(file_path).read_text(encoding="utf-8")
    return len(content.splitlines())


def read_text_file(file_path: str) -> str:
    """Read and return the contents of a text file."""
    return Path(file_path).read_text(encoding="utf-8")
