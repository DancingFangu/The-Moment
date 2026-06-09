"""Tests for task extraction orchestration."""

from unittest.mock import Mock

import pytest

from moment.extractor import TaskExtractor


def test_extractor_calls_client_generate() -> None:
    client = Mock()
    client.generate.return_value = "[]"
    extractor = TaskExtractor(client=client)

    extractor.extract("Alice: Please send the report by Friday.")

    client.generate.assert_called_once()
    prompt = client.generate.call_args.args[0]
    assert "Alice: Please send the report by Friday." in prompt


def test_extractor_returns_raw_model_text() -> None:
    client = Mock()
    client.generate.return_value = '[{"task": "Send the report"}]'
    extractor = TaskExtractor(client=client)

    result = extractor.extract("Alice: Please send the report by Friday.")

    assert result == '[{"task": "Send the report"}]'


def test_extractor_empty_chat_text_raises_error() -> None:
    client = Mock()
    extractor = TaskExtractor(client=client)

    with pytest.raises(ValueError, match="Chat text must not be empty"):
        extractor.extract("   ")

    client.generate.assert_not_called()
