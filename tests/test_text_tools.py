from python_utility_toolkit.file_tools import (
    get_file_extension,
    get_file_size,
    count_lines,
    read_text_file,
)


def test_get_file_extension(tmp_path):
    file = tmp_path / "example.TXT"
    file.write_text("Hello", encoding="utf-8")

    assert get_file_extension(str(file)) == ".txt"


def test_get_file_size(tmp_path):
    file = tmp_path / "example.txt"
    file.write_text("Hello", encoding="utf-8")

    assert get_file_size(str(file)) == 5


def test_count_lines(tmp_path):
    file = tmp_path / "example.txt"
    file.write_text("First\nSecond\nThird", encoding="utf-8")

    assert count_lines(str(file)) == 3


def test_read_text_file(tmp_path):
    file = tmp_path / "example.txt"
    file.write_text("Hello, world!", encoding="utf-8")

    assert read_text_file(str(file)) == "Hello, world!"


def test_empty_file(tmp_path):
    file = tmp_path / "empty.txt"
    file.write_text("", encoding="utf-8")

    assert count_lines(str(file)) == 0
    assert get_file_size(str(file)) == 0
