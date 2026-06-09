"""Parse and validate AI output into structured task data."""

from __future__ import annotations

import json
import re
from typing import Any

from moment.models import Priority, Task


REQUIRED_TASK_FIELDS = {
    "task",
    "deadline",
    "priority",
    "completed",
    "source",
    "evidence",
    "confidence",
}

VALID_PRIORITIES: set[Priority] = {"high", "medium", "low", "unknown"}


def parse_tasks_from_model_output(raw_text: str) -> list[Task]:
    """Parse raw model text into validated Task objects."""
    json_text = _strip_json_code_block(raw_text)

    try:
        parsed = json.loads(json_text)
    except json.JSONDecodeError as exc:
        raise ValueError("Model output is not valid JSON.") from exc

    if not isinstance(parsed, list):
        raise ValueError("Model output must be a JSON array.")

    return [_parse_task_item(item, index) for index, item in enumerate(parsed)]


def _strip_json_code_block(raw_text: str) -> str:
    text = raw_text.strip()
    match = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", text, flags=re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return text


def _parse_task_item(item: Any, index: int) -> Task:
    if not isinstance(item, dict):
        raise ValueError(f"Task item at index {index} must be a JSON object.")

    missing_fields = REQUIRED_TASK_FIELDS - item.keys()
    if missing_fields:
        missing = ", ".join(sorted(missing_fields))
        raise ValueError(f"Task item at index {index} is missing required fields: {missing}.")

    priority = item["priority"]
    if priority not in VALID_PRIORITIES:
        raise ValueError(
            f"Task item at index {index} has invalid priority: {priority!r}. "
            "Expected high, medium, low, or unknown."
        )

    return Task(
        task=item["task"],
        deadline=item["deadline"],
        priority=priority,
        completed=item["completed"],
        source=item["source"],
        evidence=item["evidence"],
        confidence=item["confidence"],
    )
