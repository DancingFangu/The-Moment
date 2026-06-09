"""Prompt templates for local task extraction."""

from __future__ import annotations


REQUIRED_JSON_FIELDS = (
    "task",
    "deadline",
    "priority",
    "completed",
    "source",
    "evidence",
    "confidence",
)


def build_task_extraction_prompt(chat_text: str) -> str:
    """Build a stable prompt for extracting structured tasks from chat text."""
    if not chat_text.strip():
        raise ValueError("Chat text must not be empty.")

    fields = "\n".join(f'- "{field}"' for field in REQUIRED_JSON_FIELDS)

    return f"""You are The Moment, a local-first task extraction system.

Extract actionable tasks from the chat text below.

Return only valid JSON. Do not include markdown, comments, explanations, or extra text.

The JSON output must be an array of objects. Each object must include exactly these fields:
{fields}

Field rules:
- "task": string, the actionable task.
- "deadline": string or null, the deadline if one is present.
- "priority": one of "high", "medium", "low", or "unknown".
- "completed": boolean or null, based only on evidence in the chat.
- "source": string, a short source reference from the chat.
- "evidence": string or null, the brief text evidence for the task.
- "confidence": number from 0.0 to 1.0.

If there are no actionable tasks, return [].
Preserve uncertainty. Do not invent tasks, deadlines, completion status, or evidence.

Chat text:
{chat_text}
"""
