# MEMORY.md

# The Moment Project Memory

This file records important architectural decisions.

It exists to preserve the reasoning behind the project.

------

## Decision 001

### Why this project exists

Many important tasks are buried inside conversations.

People often do not forget because they are careless.

They forget because information is fragmented.

The Moment exists to recover actionable information.

------

## Decision 002

### Why local-first

Chat history is private.

Raw conversations should remain on the user's device.

Local models through Ollama are preferred.

Cloud AI should never be the default.

------

## Decision 003

### Why read-only

The Moment is a secretary.

Not an autonomous agent.

It observes.

It organizes.

It reminds.

It does not send messages.

It does not modify chat history.

It does not make irreversible decisions.

------

## Decision 004

### Why start with a minimal version

The first goal is a stable pipeline.

Chat History

↓

AI Extraction

↓

JSON Output

Only after this works should the project expand.

------

## Decision 005

### Why structured output

Long summaries are difficult to manage.

Structured data can be:

- Filtered
- Sorted
- Deduplicated
- Updated
- Synchronized

The AI should transform language into data.

------

## Decision 006

### Why V1 starts with local models and a read-only reader

The first implementation step defines the task data structure and file reader before any AI integration.

This keeps the system testable without Ollama, Notion, chat databases, GUI, or automatic monitoring.

The reader only reads local text files and raises clear errors for missing or empty input.

This preserves the read-only principle from the beginning.

------

## Decision 007

### Why Ollama access is isolated behind a small client

The Ollama client is a thin boundary around local model calls.

It accepts a prompt and returns plain text without parsing JSON, extracting tasks, reading chat files, or syncing data.

This keeps AI transport separate from task logic and makes the local model dependency easy to mock in tests.

------

## Decision 008

### Why prompt building and extraction orchestration are separate

The prompt builder only turns chat text into task extraction instructions.

The extractor only sends that prompt to the local model client and returns raw text.

Neither module parses JSON, creates tasks, reads files, writes files, or syncs external systems.

This keeps the AI boundary small and makes the next parser step easier to test independently.

------

## Decision 009

### Why model output parsing is strict

The parser is the trust boundary between local AI output and structured task data.

It accepts only JSON arrays, with optional markdown JSON code fences because local models often wrap JSON that way.

It validates required fields and priority values before creating Task objects.

Invalid or incomplete model output should fail clearly instead of silently becoming unreliable task data.

------

## Decision 010

### Why V1 storage writes simple JSON files

V1 stores validated tasks as a local JSON array.

The storage layer only writes the specified output path and creates missing parent directories.

It does not read chat history, call AI, sync Notion, deduplicate tasks, or update task status.

This keeps local structured output simple and auditable.

------

## Decision 011

### Why the V1 entry point only orchestrates existing modules

The command-line entry point connects the completed V1 modules into one local pipeline.

It reads one configured chat file, calls the extractor, parses model JSON, and writes one local JSON output file.

It does not add Notion sync, chat database integration, GUI behavior, automatic monitoring, multi-file scanning, deduplication, or status updates.

This keeps V1 focused on proving the stable local pipeline before expanding scope.

------

## Decision 012

### Why reader ignores comment lines

The default sample chat file may contain human-facing setup notes.

Lines beginning with `#` are treated as local comments and are not sent to the model.

This keeps example instructions out of task extraction while preserving the read-only behavior toward the source file.

------

## Decision 013

### Why debug mode is enabled by default

Local model behavior can be difficult to inspect from final JSON alone.

V1 saves each pipeline stage under `data/output/debug/` so extraction and parsing issues can be diagnosed later.

The debug files are local artifacts only.

They are not uploaded, synced, or sent to any external service.

------

## Decision 014

### Why V1.5 uses inbox and processed directories

Single-file input is too easy to overwrite or leave ambiguous over time.

V1.5 reads `.txt` files from `data/inbox/`, processes each file once, and moves successful files to `data/processed/`.

Failed files remain in `data/inbox/` so the user can inspect and retry them.

The system still does not read WeChat databases, decrypt files, inspect chat app processes, monitor folders, or sync raw conversations.

------

## Current Version

V1.5

Features:

- Read text files
- Process multiple inbox text files
- Archive successful input files
- Leave failed input files for retry
- Ignore comment lines in chat input
- Task data structure
- Local Ollama client
- Task extraction prompt builder
- Task extraction orchestration
- JSON model output parser
- Local JSON task storage
- V1 command-line pipeline
- Default local debug artifacts
- Local AI analysis
- Task extraction
- Deadline detection
- Priority estimation
- Completion detection
- JSON output

Not supported yet:

- Automatic monitoring
- Direct WeChat integration
- Autonomous actions
- Multi-device synchronization

------

## Technical Direction

Python

↓

Ollama

↓

Qwen

↓

JSON

↓

Notion

------

## Future Roadmap

V2

Multiple chat sources.

Task deduplication.

Unified task pool.

------

V3

Notion synchronization.

------

V4

Continuous conversation analysis.

Automatic task discovery.

Automatic completion tracking.

------

## Design Priorities

Privacy > Features

Stability > Fancy Ideas

Simplicity > Complexity

Maintainability > Overengineering

Human Confirmation > AI Autonomy

------

## Note To Future Developers

If a feature is powerful but reduces privacy, safety, or user control,

do not build it.

The Moment should be trusted before it becomes intelligent.
