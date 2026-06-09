"""Tests for the V1.5 pipeline entry point."""

import json
from io import StringIO
from pathlib import Path
from unittest.mock import Mock

from moment.main import run_pipeline


def test_run_pipeline_processes_multiple_txt_files(tmp_path: Path) -> None:
    inbox_dir = tmp_path / "inbox"
    processed_dir = tmp_path / "processed"
    output_path = tmp_path / "output" / "tasks.json"
    debug_dir = tmp_path / "output" / "debug"
    inbox_dir.mkdir()
    (inbox_dir / "a.txt").write_text("Alice: Send the report by Friday.", encoding="utf-8")
    (inbox_dir / "b.txt").write_text("Bob: Book the meeting room.", encoding="utf-8")
    client = Mock()
    client.generate.side_effect = [
        _raw_task("Send the report", "Friday", "high"),
        _raw_task("Book the meeting room", None, "medium"),
    ]
    stdout = StringIO()
    stderr = StringIO()

    exit_code = run_pipeline(
        inbox_dir=inbox_dir,
        processed_dir=processed_dir,
        output_path=output_path,
        client=client,
        debug_dir=debug_dir,
        stdout=stdout,
        stderr=stderr,
    )

    assert exit_code == 0
    assert stderr.getvalue() == ""
    assert client.generate.call_count == 2

    with output_path.open(encoding="utf-8") as file:
        data = json.load(file)

    assert [item["task"] for item in data] == ["Send the report", "Book the meeting room"]
    assert "Read inbox directory:" in stdout.getvalue()
    assert "Extracted tasks: 2" in stdout.getvalue()
    assert (debug_dir / "input_chat.txt").exists()
    assert (debug_dir / "generated_prompt.txt").exists()
    assert (debug_dir / "raw_model_output.txt").exists()
    assert (debug_dir / "parsed_tasks.json").exists()
    assert (debug_dir / "final_tasks.json").exists()


def test_run_pipeline_moves_successful_files_to_processed(tmp_path: Path) -> None:
    inbox_dir = tmp_path / "inbox"
    processed_dir = tmp_path / "processed"
    inbox_dir.mkdir()
    input_file = inbox_dir / "chat.txt"
    input_file.write_text("Alice: Send the report by Friday.", encoding="utf-8")
    client = Mock()
    client.generate.return_value = _raw_task("Send the report", "Friday", "high")

    exit_code = run_pipeline(
        inbox_dir=inbox_dir,
        processed_dir=processed_dir,
        output_path=tmp_path / "tasks.json",
        client=client,
        debug_dir=tmp_path / "debug",
        stdout=StringIO(),
        stderr=StringIO(),
    )

    assert exit_code == 0
    assert not input_file.exists()
    assert (processed_dir / "chat.txt").exists()


def test_run_pipeline_keeps_failed_files_in_inbox(tmp_path: Path) -> None:
    inbox_dir = tmp_path / "inbox"
    processed_dir = tmp_path / "processed"
    output_path = tmp_path / "tasks.json"
    inbox_dir.mkdir()
    input_file = inbox_dir / "chat.txt"
    input_file.write_text("Alice: Send the report by Friday.", encoding="utf-8")
    client = Mock()
    client.generate.return_value = "not json"
    stdout = StringIO()
    stderr = StringIO()

    exit_code = run_pipeline(
        inbox_dir=inbox_dir,
        processed_dir=processed_dir,
        output_path=output_path,
        client=client,
        debug_dir=tmp_path / "debug",
        stdout=stdout,
        stderr=stderr,
    )

    assert exit_code == 1
    assert input_file.exists()
    assert not (processed_dir / "chat.txt").exists()
    assert "Model output is not valid JSON" in stderr.getvalue()


def test_run_pipeline_does_not_overwrite_processed_file_with_same_name(tmp_path: Path) -> None:
    inbox_dir = tmp_path / "inbox"
    processed_dir = tmp_path / "processed"
    inbox_dir.mkdir()
    processed_dir.mkdir()
    input_file = inbox_dir / "chat.txt"
    existing_processed = processed_dir / "chat.txt"
    input_file.write_text("Alice: Send the report by Friday.", encoding="utf-8")
    existing_processed.write_text("existing content", encoding="utf-8")
    client = Mock()
    client.generate.return_value = _raw_task("Send the report", "Friday", "high")

    exit_code = run_pipeline(
        inbox_dir=inbox_dir,
        processed_dir=processed_dir,
        output_path=tmp_path / "tasks.json",
        client=client,
        debug_dir=tmp_path / "debug",
        stdout=StringIO(),
        stderr=StringIO(),
    )

    assert exit_code == 0
    assert existing_processed.read_text(encoding="utf-8") == "existing content"
    archived_files = sorted(processed_dir.glob("chat*.txt"))
    assert len(archived_files) == 2
    assert any(path.name.startswith("chat_") for path in archived_files)


def _raw_task(task: str, deadline: str | None, priority: str) -> str:
    deadline_value = json.dumps(deadline)
    return f"""
    [
      {{
        "task": "{task}",
        "deadline": {deadline_value},
        "priority": "{priority}",
        "completed": false,
        "source": "chat.txt",
        "evidence": "{task}",
        "confidence": 0.9
      }}
    ]
    """
