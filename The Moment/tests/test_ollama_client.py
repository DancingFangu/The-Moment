"""Tests for the local Ollama client wrapper."""

from unittest.mock import Mock

import pytest

from moment.ollama_client import OllamaClient


def test_generate_calls_ollama_chat() -> None:
    ollama = Mock()
    ollama.chat.return_value = {"message": {"content": "hello"}}
    client = OllamaClient(ollama_module=ollama)

    client.generate("Say hello")

    ollama.chat.assert_called_once_with(
        model="qwen3:8b",
        messages=[{"role": "user", "content": "Say hello"}],
    )


def test_generate_returns_message_content() -> None:
    ollama = Mock()
    ollama.chat.return_value = {"message": {"content": "plain text response"}}
    client = OllamaClient(ollama_module=ollama)

    result = client.generate("Extract tasks")

    assert result == "plain text response"


def test_generate_wraps_ollama_errors_with_clear_message() -> None:
    ollama = Mock()
    ollama.chat.side_effect = ConnectionError("connection refused")
    client = OllamaClient(ollama_module=ollama)

    with pytest.raises(RuntimeError, match="Failed to call local Ollama") as error:
        client.generate("Extract tasks")

    assert isinstance(error.value.__cause__, ConnectionError)
