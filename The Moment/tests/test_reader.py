"""Tests for the chat reader module."""

from pathlib import Path

import pytest

from moment.reader import read_chat_file


def test_read_chat_file_returns_content(tmp_path: Path) -> None:
    chat_file = tmp_path / "chat.txt"
    chat_file.write_text("Alice: Please send the report by Friday.\n", encoding="utf-8")

    content = read_chat_file(chat_file)

    assert content == "Alice: Please send the report by Friday.\n"


def test_read_chat_file_filters_comment_lines(tmp_path: Path) -> None:
    chat_file = tmp_path / "chat.txt"
    chat_file.write_text(
        "# Sample chat input for V1.\n"
        "Alice: Please send the report by Friday.\n"
        "  # Replace this file with exported chat text.\n"
        "Bob: Got it.\n",
        encoding="utf-8",
    )

    content = read_chat_file(chat_file)

    assert content == "Alice: Please send the report by Friday.\nBob: Got it.\n"


def test_read_chat_file_missing_file_raises_clear_error(tmp_path: Path) -> None:
    missing_file = tmp_path / "missing.txt"

    with pytest.raises(FileNotFoundError, match="Chat input file does not exist"):
        read_chat_file(missing_file)


def test_read_chat_file_empty_file_raises_clear_error(tmp_path: Path) -> None:
    empty_file = tmp_path / "empty.txt"
    empty_file.write_text("   \n", encoding="utf-8")

    with pytest.raises(ValueError, match="Chat input file is empty"):
        read_chat_file(empty_file)


def test_read_chat_file_comment_only_file_raises_clear_error(tmp_path: Path) -> None:
    comment_only_file = tmp_path / "comments.txt"
    comment_only_file.write_text("# Only a comment\n  # Another comment\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Chat input file is empty"):
        read_chat_file(comment_only_file)
