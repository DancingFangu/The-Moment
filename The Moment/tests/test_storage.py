"""Tests for local JSON task storage."""

import json
from pathlib import Path

from moment.models import Task
from moment.storage import write_tasks_to_json


def test_write_tasks_to_json_writes_tasks_file(tmp_path: Path) -> None:
    output_path = tmp_path / "tasks.json"
    tasks = [
        Task(
            task="Send the report",
            deadline="Friday",
            priority="high",
            completed=False,
            source="chat.txt",
            evidence="Please send the report by Friday.",
            confidence=0.9,
        )
    ]

    write_tasks_to_json(tasks, output_path)

    assert output_path.exists()


def test_write_tasks_to_json_creates_missing_output_directory(tmp_path: Path) -> None:
    output_path = tmp_path / "missing" / "nested" / "tasks.json"

    write_tasks_to_json([], output_path)

    assert output_path.exists()


def test_write_tasks_to_json_output_can_be_loaded(tmp_path: Path) -> None:
    output_path = tmp_path / "tasks.json"
    tasks = [
        Task(
            task="Send the report",
            deadline=None,
            priority="unknown",
            completed=None,
            source="chat.txt",
            evidence=None,
            confidence=0.5,
        )
    ]

    write_tasks_to_json(tasks, output_path)

    with output_path.open(encoding="utf-8") as file:
        data = json.load(file)

    assert data == [
        {
            "task": "Send the report",
            "deadline": None,
            "priority": "unknown",
            "completed": None,
            "source": "chat.txt",
            "evidence": None,
            "confidence": 0.5,
        }
    ]


def test_write_tasks_to_json_preserves_chinese_characters(tmp_path: Path) -> None:
    output_path = tmp_path / "tasks.json"
    tasks = [
        Task(
            task="发送报告",
            deadline="周五",
            priority="high",
            completed=False,
            source="chat.txt",
            evidence="请在周五前发送报告。",
            confidence=0.9,
        )
    ]

    write_tasks_to_json(tasks, output_path)

    content = output_path.read_text(encoding="utf-8")
    assert "发送报告" in content
    assert "\\u53d1" not in content


def test_write_tasks_to_json_can_write_empty_task_list(tmp_path: Path) -> None:
    output_path = tmp_path / "tasks.json"

    write_tasks_to_json([], output_path)

    with output_path.open(encoding="utf-8") as file:
        data = json.load(file)

    assert data == []
