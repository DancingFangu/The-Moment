"""Shared data models for structured task output."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Literal


Priority = Literal["high", "medium", "low", "unknown"]


@dataclass
class Task:
    """A structured task extracted from chat history."""

    task: str
    deadline: str | None
    priority: Priority
    completed: bool | None
    source: str
    evidence: str | None
    confidence: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Task confidence must be between 0.0 and 1.0.")

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-serializable dictionary."""
        return asdict(self)
