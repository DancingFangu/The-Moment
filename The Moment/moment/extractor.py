"""Extract task candidates using a local Ollama model."""

from __future__ import annotations

from moment.ollama_client import OllamaClient
from moment.prompts import build_task_extraction_prompt


class TaskExtractor:
    """Build task extraction prompts and return raw model output."""

    def __init__(self, client: OllamaClient) -> None:
        self.client = client

    def extract(self, chat_text: str) -> str:
        """Return raw model text for a chat transcript."""
        prompt = build_task_extraction_prompt(chat_text)
        return self.client.generate(prompt)
