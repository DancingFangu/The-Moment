# The Moment

The Moment is a local-first AI secretary for recovering actionable tasks from local chat history.

Version 1.5 focuses on a simple, stable inbox pipeline:

```text
data/inbox/*.txt
-> local AI analysis
-> tasks.json
-> data/processed/
```

The system is read-only toward chat history. It does not send messages, modify conversations, or take autonomous action.

## V1 Scope

- Read local chat text.
- Extract actionable tasks with a local model.
- Detect deadlines, priority, and completion signals.
- Write structured JSON output.

Notion sync, automatic monitoring, and direct chat app integrations are intentionally out of scope for V1.

## Run V1.5

Install the package in editable mode:

```bash
pip install -e .
```

Make sure local Ollama is running and the default model is available:

```bash
ollama serve
ollama pull qwen3:8b
```

Put one or more chat text files in:

```text
data/inbox/
```

Run the V1.5 pipeline:

```bash
python -m moment.main
```

The output will be written to:

```text
data/output/tasks.json
```

After a file is processed successfully, it is moved to:

```text
data/processed/
```

The original filename is preserved. If a file with the same name already exists in `data/processed/`, The Moment appends a timestamp before moving it so existing files are not overwritten.

If model calling or JSON parsing fails for a file, that file stays in `data/inbox/` so it can be retried later.

Debug mode is enabled by default. Each run also writes local debug files to:

```text
data/output/debug/
├── input_chat.txt
├── generated_prompt.txt
├── raw_model_output.txt
├── parsed_tasks.json
└── final_tasks.json
```

These files stay on the local machine. They are not uploaded anywhere. They exist to make model behavior easier to inspect when extraction quality or JSON parsing needs debugging.

V1.5 only processes `.txt` files already placed in `data/inbox/`. It does not connect to Notion, read chat databases, decrypt files, read WeChat processes, open a GUI, or monitor files automatically.

## Reprocess A File

To reprocess a file, move it from `data/processed/` back into `data/inbox/`, then run:

```bash
python -m moment.main
```
