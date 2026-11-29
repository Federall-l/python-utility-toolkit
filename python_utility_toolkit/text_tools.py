def count_words(text: str) -> int:
    """Return the number of words in a text."""
    return len(text.split())


def reverse_text(text: str) -> str:
    """Return the text in reverse order."""
    return text[::-1]


def count_characters(text: str) -> int:
    """Return the number of characters, including spaces."""
    return len(text)
