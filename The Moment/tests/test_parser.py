"""Tests for the task parser module."""

import pytest

from moment.parser import parse_tasks_from_model_output


def test_parse_tasks_from_pure_json_array() -> None:
    tasks = parse_tasks_from_model_output(
        """
        [
          {
            "task": "Send the report",
            "deadline": "Friday",
            "priority": "high",
            "completed": false,
            "source": "chat.txt",
            "evidence": "Please send the report by Friday.",
            "confidence": 0.9
          }
        ]
        """
    )

    assert len(tasks) == 1
    assert tasks[0].task == "Send the report"
    assert tasks[0].priority == "high"
    assert tasks[0].confidence == 0.9


def test_parse_tasks_from_markdown_json_code_block() -> None:
    tasks = parse_tasks_from_model_output(
        """
        ```json
        [
          {
            "task": "Book the meeting room",
            "deadline": null,
            "priority": "medium",
            "completed": null,
            "source": "chat.txt",
            "evidence": "Can you book the meeting room?",
            "confidence": 0.75
          }
        ]
        ```
        """
    )

    assert len(tasks) == 1
    assert tasks[0].task == "Book the meeting room"
    assert tasks[0].deadline is None


def test_parse_tasks_invalid_json_raises_error() -> None:
    with pytest.raises(ValueError, match="not valid JSON"):
        parse_tasks_from_model_output("[not valid json")


def test_parse_tasks_missing_field_raises_error() -> None:
    with pytest.raises(ValueError, match="missing required fields"):
        parse_tasks_from_model_output(
            """
            [
              {
                "task": "Send the report",
                "deadline": "Friday",
                "priority": "high",
                "completed": false,
                "source": "chat.txt",
                "confidence": 0.9
              }
            ]
            """
        )


def test_parse_tasks_invalid_priority_raises_error() -> None:
    with pytest.raises(ValueError, match="invalid priority"):
        parse_tasks_from_model_output(
            """
            [
              {
                "task": "Send the report",
                "deadline": "Friday",
                "priority": "urgent",
                "completed": false,
                "source": "chat.txt",
                "evidence": "Please send the report by Friday.",
                "confidence": 0.9
              }
            ]
            """
        )


def test_parse_tasks_confidence_out_of_range_raises_error() -> None:
    with pytest.raises(ValueError, match="confidence must be between 0.0 and 1.0"):
        parse_tasks_from_model_output(
            """
            [
              {
                "task": "Send the report",
                "deadline": "Friday",
                "priority": "high",
                "completed": false,
                "source": "chat.txt",
                "evidence": "Please send the report by Friday.",
                "confidence": 1.5
              }
            ]
            """
        )
