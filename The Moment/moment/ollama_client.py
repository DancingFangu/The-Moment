"""Thin local Ollama client wrapper."""

from __future__ import annotations

from importlib import import_module
from typing import Any


DEFAULT_MODEL = "qwen3:8b"


class OllamaClient:
    """Call a local Ollama model and return plain text."""

    def __init__(self, model: str = DEFAULT_MODEL, ollama_module: Any | None = None) -> None:
        self.model = model
        self._ollama = ollama_module

    def generate(self, prompt: str) -> str:
        """Send a prompt to local Ollama and return message content."""
        if not prompt.strip():
            raise ValueError("Ollama prompt must not be empty.")

        ollama = self._ollama or self._load_ollama()

        try:
            response = ollama.chat(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
            )
        except Exception as exc:
            raise RuntimeError(
                "Failed to call local Ollama. Make sure Ollama is installed, "
                "Ollama is running, and model 'qwen3:8b' is available."
            ) from exc

        try:
            content = response["message"]["content"]
        except (KeyError, TypeError) as exc:
            raise RuntimeError("Unexpected Ollama response format: missing message.content.") from exc

        if not isinstance(content, str):
            raise RuntimeError("Unexpected Ollama response format: message.content must be a string.")

        return content

    def _load_ollama(self) -> Any:
        try:
            return import_module("ollama")
        except ImportError as exc:
            raise RuntimeError(
                "The Ollama Python package is not installed.\n\n"
                "Please run:\n\n"
                "pip install ollama\n\n"
                "If you are using a virtual environment:\n\n"
                "source .venv/bin/activate\n"
                "pip install ollama"
            ) from exc
