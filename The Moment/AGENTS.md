# AGENTS.md

# The Moment

## Mission

The Moment is a local-first AI secretary.

It is not a chatbot and not an autonomous office assistant.

Its responsibilities are limited to:

- Read local chat history.
- Extract actionable tasks.
- Identify deadlines.
- Estimate task priority.
- Detect whether a task has been completed.
- Synchronize structured results to the user's Notion workspace.

------

## Core Principles

### Privacy First

User conversations belong to the user.

All processing should happen locally whenever possible.

Do not upload raw chat history.

Do not depend on cloud AI services by default.

Do not collect or store unnecessary user information.

------

### Read Only

The Moment is an observer.

It may:

- Read chat history.
- Analyze conversations.
- Extract tasks.
- Generate suggestions.

It must never:

- Modify chat records.
- Delete files.
- Send messages.
- Reply on behalf of the user.
- Perform risky actions automatically.

------

### Human In Control

AI helps people make decisions.

AI does not replace people.

The system may:

- Suggest
- Remind
- Organize
- Classify
- Estimate

The final decision always belongs to the user.

When uncertainty exists, preserve it.

Never pretend to know more than the available evidence.

------

### Prefer Structured Data

Natural language is not the final product.

The primary goal is to convert conversations into structured information.

Preferred output:

{
"task": "",
"deadline": "",
"priority": "",
"completed": false,
"source": "",
"confidence": 0.0
}

Structured data is preferred over long summaries.

------

## Current Scope

Version 1 only supports:

Chat History

↓

Local AI Analysis

↓

JSON Tasks

No chat software integration.

No automatic monitoring.

No autonomous actions.

Keep the system simple.

------

## Development Guidelines

### Keep It Simple

Prefer simple solutions.

Avoid unnecessary abstractions.

Do not build for imaginary future problems.

------

### Single Responsibility

Each module should have one purpose.

Reader

Extract data.

Extractor

Find tasks.

Parser

Build structured output.

Sync

Synchronize with Notion.

------

### Local First

Preferred stack:

Python

- 

Ollama

- 

Local Open Source Models

- 

Local Storage

- 

Notion API

Avoid unnecessary infrastructure.

------

### Maintainability

Readable code is better than clever code.

Avoid overengineering.

Avoid premature optimization.

------

## Long-Term Vision

The Moment should become a trustworthy local AI secretary.

It should not create more information.

It should help users notice what deserves action.

Its purpose is to protect the important moments that would otherwise be forgotten.