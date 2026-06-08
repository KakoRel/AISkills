---
name: readme-generator
description: Generate or improve README files for software projects. Use when the user asks to create README.md, document setup, explain project structure, add usage instructions, or make a repository easier to understand.
---

# README Generator

## Goal

Create README files that help a new user understand, install, configure, and run the project.

## Workflow

1. Inspect the project structure, entrypoints, dependency files, environment examples, and existing docs.
2. Identify the audience: portfolio viewer, developer, teammate, API user, or end user.
3. Write only instructions that match the actual project.
4. Include configuration and secret handling when the project uses environment variables.
5. Keep the README practical. Avoid marketing filler.

## Default Structure

```markdown
# Project Name

One-paragraph description.

## Features

- Main capability
- Secondary capability

## How It Works

Short architecture or workflow explanation.

## Setup

Install commands.

## Configuration

Required environment variables.

## Run

Start commands.

## Project Structure

Small tree with important files only.
```

## Quality Rules

- Prefer exact commands over vague guidance.
- Mention where API keys come from, but never include real keys.
- Keep directory trees short and useful.
- If commands differ by OS, prefer the current user's OS.
- If the app has a UI, mention the local URL only when known or conventional.
- If the project stores generated files, explain whether they are committed or ignored.

## For AI Projects

Include:

- Model provider and model names.
- Required API key environment variables.
- Data flow: input, indexing or processing, model call, output.
- Limitations such as scanned PDFs, private data, rate limits, or paid APIs.

## Final Check

Before finishing, verify that every command references files that exist and every environment variable matches the code.
