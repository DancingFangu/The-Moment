# ARCHITECTURE.md

# System Architecture

## Overview

The Moment follows a simple pipeline.

Chat History

↓

Reader

↓

AI Extractor

↓

Task Parser

↓

Task Storage

↓

Notion Sync

------

## Reader

Responsibilities:

- Read local files
- Parse conversations
- Normalize formats

Reader should never modify data.

------

## AI Extractor

Responsibilities:

- Understand conversations
- Detect actionable items
- Estimate deadlines
- Estimate priorities
- Estimate completion state

Runs locally through Ollama.

------

## Task Parser

Responsibilities:

- Convert AI output into JSON
- Validate fields
- Normalize formats
- Reject invalid results

------

## Task Storage

Responsibilities:

- Store structured tasks
- Support updates
- Support deduplication

Local storage is preferred.

------

## Notion Sync

Responsibilities:

- Synchronize task data
- Preserve local-first principles

Never upload raw chat history.

Only structured task information may be synchronized.

------

## Design Constraints

The architecture must satisfy:

Privacy First

Read Only

Human In Control

Simple Before Complex

Local Before Cloud

------

## Data Flow

Chat

↓

Reader

↓

Ollama

↓

Extractor

↓

Parser

↓

JSON

↓

Notion

------

## Future Extensions

Possible future readers:

- WeChat
- QQ
- Feishu
- Apple Messages
- Email
- Exported HTML
- Exported TXT

These modules should follow the same interface.

No extension should violate the core principles.