"""Persist structured task data to local JSON storage."""

from __future__ import annotations

import json
from pathlib import Path

from moment.models import Task


def write_tasks_to_json(tasks: list[Task], output_path: str | Path) -> None:
    """Write structured tasks to a local JSON file."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    payload = [task.to_dict() for task in tasks]

    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
