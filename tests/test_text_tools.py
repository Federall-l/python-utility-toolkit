from python_utility_toolkit import (
    count_words,
    reverse_text,
    count_characters,
)


def test_count_words():
    assert count_words("Hello world") == 2


def test_reverse_text():
    assert reverse_text("hello") == "olleh"


def test_count_characters():
    assert count_characters("hello") == 5


def test_empty_text():
    assert count_words("") == 0
    assert reverse_text("") == ""
    assert count_characters("") == 0
