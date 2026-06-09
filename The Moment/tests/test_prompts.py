"""Tests for task extraction prompts."""

import pytest

from moment.prompts import REQUIRED_JSON_FIELDS, build_task_extraction_prompt


def test_build_task_extraction_prompt_with_chat_text() -> None:
    prompt = build_task_extraction_prompt("Alice: Please send the report by Friday.")

    assert "Alice: Please send the report by Friday." in prompt
    assert "Return only valid JSON" in prompt


def test_build_task_extraction_prompt_contains_required_json_fields() -> None:
    prompt = build_task_extraction_prompt("Alice: Please send the report by Friday.")

    for field in REQUIRED_JSON_FIELDS:
        assert f'"{field}"' in prompt


def test_build_task_extraction_prompt_empty_text_raises_error() -> None:
    with pytest.raises(ValueError, match="Chat text must not be empty"):
        build_task_extraction_prompt("   \n")
