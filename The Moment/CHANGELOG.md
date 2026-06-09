# CHANGELOG.md

# Changelog

All notable changes to The Moment will be documented here.

------

## [0.1.0] - 2026-06-08

### Added

- Project initialized.
- Local-first architecture selected.
- Privacy-first policy established.
- Read-only principle established.
- Ollama selected as the local inference engine.
- Qwen selected as the initial language model.
- JSON-based task extraction pipeline defined.
- Initial project file framework created.
- Added the V1 `Task` data structure.
- Added a read-only chat text reader.
- Added tests for task models and chat file reading.
- Fixed package metadata so editable installs can expose the `moment` package to tests.
- Added a thin `OllamaClient` wrapper for local model calls.
- Added mocked tests for Ollama client behavior and error handling.
- Added a stable task extraction prompt builder.
- Added `TaskExtractor` to connect prompt building with raw Ollama client output.
- Added tests for prompts and extraction orchestration.
- Added JSON parser for converting raw model output into validated `Task` objects.
- Added parser tests for plain JSON, markdown JSON blocks, invalid JSON, missing fields, invalid priorities, and confidence validation.
- Added local JSON storage for writing `Task` lists to `tasks.json`.
- Added storage tests for directory creation, JSON readability, Chinese text preservation, and empty task lists.
- Added the V1 pipeline entry point for `python -m moment.main`.
- Added main pipeline tests with mocked Ollama output.
- Documented how to run V1 locally.
- Improved the missing Ollama Python SDK error message with install instructions.
- Added `run.sh` for one-command test and V1 execution.
- Updated the reader to ignore comment lines that start with `#`.
- Added default debug mode with local artifacts for input chat, generated prompt, raw model output, parsed tasks, and final tasks.
- Updated V1.5 input management to process `data/inbox/*.txt`.
- Added `data/processed/` archiving for successfully processed chat files.
- Added collision-safe processed file moves using timestamped filenames.
- Kept failed files in `data/inbox/` for retry.

### Planned

- Task extraction.
- Deadline detection.
- Priority estimation.
- Completion detection.

------

## Future Milestones

### Version 0.2.0

- Multiple chat sources.
- Task deduplication.
- Unified local task storage.

### Version 0.3.0

- Notion synchronization.

### Version 0.4.0

- Continuous conversation monitoring.
- Automatic completion tracking.
- Incremental task updates.
