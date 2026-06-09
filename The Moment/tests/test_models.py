"""Tests for structured task models."""

import pytest

from moment.models import Task


def test_task_can_be_created() -> None:
    task = Task(
        task="Send the report",
        deadline="Friday",
        priority="high",
        completed=False,
        source="sample_chat.txt",
        evidence="Please send the report by Friday.",
        confidence=0.9,
    )

    assert task.task == "Send the report"
    assert task.deadline == "Friday"
    assert task.priority == "high"
    assert task.completed is False
    assert task.confidence == 0.9


def test_task_confidence_below_range_raises_error() -> None:
    with pytest.raises(ValueError, match="confidence must be between 0.0 and 1.0"):
        Task(
            task="Send the report",
            deadline=None,
            priority="medium",
            completed=None,
            source="sample_chat.txt",
            evidence=None,
            confidence=-0.1,
        )


def test_task_confidence_above_range_raises_error() -> None:
    with pytest.raises(ValueError, match="confidence must be between 0.0 and 1.0"):
        Task(
            task="Send the report",
            deadline=None,
            priority="medium",
            completed=None,
            source="sample_chat.txt",
            evidence=None,
            confidence=1.1,
        )


def test_task_can_convert_to_dict() -> None:
    task = Task(
        task="Send the report",
        deadline=None,
        priority="unknown",
        completed=None,
        source="sample_chat.txt",
        evidence=None,
        confidence=0.5,
    )

    assert task.to_dict() == {
        "task": "Send the report",
        "deadline": None,
        "priority": "unknown",
        "completed": None,
        "source": "sample_chat.txt",
        "evidence": None,
        "confidence": 0.5,
    }
