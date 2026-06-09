"""Command-line entry point for The Moment."""

from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path
from typing import TextIO

from moment.extractor import TaskExtractor
from moment.models import Task
from moment.ollama_client import DEFAULT_MODEL, OllamaClient
from moment.parser import parse_tasks_from_model_output
from moment.prompts import build_task_extraction_prompt
from moment.reader import read_chat_file
from moment.storage import write_tasks_to_json


DEFAULT_INBOX_DIR = Path("data/inbox")
DEFAULT_PROCESSED_DIR = Path("data/processed")
DEFAULT_OUTPUT_PATH = Path("data/output/tasks.json")
DEFAULT_DEBUG_DIR = Path("data/output/debug")


def run_pipeline(
    inbox_dir: str | Path = DEFAULT_INBOX_DIR,
    processed_dir: str | Path = DEFAULT_PROCESSED_DIR,
    output_path: str | Path = DEFAULT_OUTPUT_PATH,
    client: OllamaClient | None = None,
    debug: bool = True,
    debug_dir: str | Path = DEFAULT_DEBUG_DIR,
    stdout: TextIO = sys.stdout,
    stderr: TextIO = sys.stderr,
) -> int:
    """Run the V1.5 inbox-to-tasks pipeline."""
    inbox_path = Path(inbox_dir)
    processed_path = Path(processed_dir)
    output_file = Path(output_path)
    debug_path = Path(debug_dir)
    ollama_client = client or OllamaClient(model=DEFAULT_MODEL)
    extractor = TaskExtractor(ollama_client)
    all_tasks: list[Task] = []
    debug_input_parts: list[str] = []
    debug_prompt_parts: list[str] = []
    debug_raw_parts: list[str] = []
    had_error = False

    if not inbox_path.exists():
        print(f"Error: Inbox directory does not exist: {inbox_path}", file=stderr)
        return 1

    input_files = sorted(path for path in inbox_path.glob("*.txt") if path.is_file())
    if not input_files:
        print(f"No .txt files found in inbox: {inbox_path}", file=stdout)
        return 0

    for input_file in input_files:
        try:
            chat_text = read_chat_file(input_file)
            prompt = build_task_extraction_prompt(chat_text)
            if debug:
                debug_input_parts.append(_format_debug_section(input_file, chat_text))
                debug_prompt_parts.append(_format_debug_section(input_file, prompt))

            raw_output = extractor.extract(chat_text)
            if debug:
                debug_raw_parts.append(_format_debug_section(input_file, raw_output))

            tasks = parse_tasks_from_model_output(raw_output)
            moved_path = _move_to_processed(input_file, processed_path)
            all_tasks.extend(tasks)
            print(f"Processed input file: {input_file}", file=stdout)
            print(f"Moved to processed: {moved_path}", file=stdout)
        except (FileNotFoundError, ValueError, RuntimeError) as exc:
            had_error = True
            print(f"Error processing {input_file}: {exc}", file=stderr)
        except OSError as exc:
            had_error = True
            print(f"Error processing {input_file}: Failed to move processed file: {exc}", file=stderr)

    try:
        write_tasks_to_json(all_tasks, output_file)
        if debug:
            _write_debug_text(debug_path / "input_chat.txt", "\n".join(debug_input_parts))
            _write_debug_text(debug_path / "generated_prompt.txt", "\n".join(debug_prompt_parts))
            _write_debug_text(debug_path / "raw_model_output.txt", "\n".join(debug_raw_parts))
            write_tasks_to_json(all_tasks, debug_path / "parsed_tasks.json")
            write_tasks_to_json(all_tasks, debug_path / "final_tasks.json")
    except OSError as exc:
        print(f"Error: Failed to write tasks JSON: {exc}", file=stderr)
        return 1

    print(f"Read inbox directory: {inbox_path}", file=stdout)
    print(f"Wrote output file: {output_file}", file=stdout)
    print(f"Extracted tasks: {len(all_tasks)}", file=stdout)
    return 1 if had_error else 0


def _write_debug_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _format_debug_section(input_file: Path, content: str) -> str:
    return f"===== {input_file} =====\n{content}"


def _move_to_processed(input_file: Path, processed_dir: Path) -> Path:
    processed_dir.mkdir(parents=True, exist_ok=True)
    target = processed_dir / input_file.name

    if target.exists():
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        target = processed_dir / f"{input_file.stem}_{timestamp}{input_file.suffix}"
        counter = 1
        while target.exists():
            target = processed_dir / f"{input_file.stem}_{timestamp}_{counter}{input_file.suffix}"
            counter += 1

    return input_file.replace(target)


def main() -> int:
    """CLI entry point."""
    return run_pipeline()


if __name__ == "__main__":
    raise SystemExit(main())
