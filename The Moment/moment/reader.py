"""Read local chat history without modifying source data."""

from __future__ import annotations

from pathlib import Path


DEFAULT_CHAT_PATH = Path("data/inbox/chat.txt")


def read_chat_file(path: str | Path = DEFAULT_CHAT_PATH) -> str:
    """Read a local chat text file without modifying it."""
    chat_path = Path(path)

    if not chat_path.exists():
        raise FileNotFoundError(f"Chat input file does not exist: {chat_path}")

    if not chat_path.is_file():
        raise ValueError(f"Chat input path is not a file: {chat_path}")

    content = chat_path.read_text(encoding="utf-8")
    content = _remove_comment_lines(content)

    if not content.strip():
        raise ValueError(f"Chat input file is empty: {chat_path}")

    return content


def _remove_comment_lines(content: str) -> str:
    return "".join(
        line for line in content.splitlines(keepends=True) if not line.lstrip().startswith("#")
    )
