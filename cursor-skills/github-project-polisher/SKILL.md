---
name: github-project-polisher
description: Prepare projects for publishing on GitHub by improving README files, .gitignore rules, environment examples, repository structure, and first-push readiness. Use when the user asks to publish a project, prepare a repository, clean up files before GitHub, or make a project portfolio-ready.
---

# GitHub Project Polisher

## Goal

Make a local project safe, readable, and useful as a GitHub repository.

## Workflow

1. Inspect the project structure and identify the app entrypoint, dependency files, docs, generated files, secrets, and local artifacts.
2. Check that sensitive or bulky files are ignored: `.env`, virtual environments, caches, databases, build output, logs, uploaded private files, and local indexes.
3. Ensure the repository has a clear `README.md`, `.gitignore`, `.env.example`, and dependency instructions.
4. Keep project changes scoped. Do not rewrite the app just to polish the repository.
5. Verify that setup and run commands are accurate for the detected OS and package manager.
6. Suggest a concise first commit message if the user asks for one.

## Checklist

- `README.md` explains what the project does, how it works, how to install, and how to run it.
- `.env.example` contains variable names with placeholder values only.
- `.gitignore` excludes secrets, local environments, caches, generated stores, and private data.
- Dependency file exists: `requirements.txt`, `pyproject.toml`, `package.json`, or equivalent.
- Example commands are copy-pasteable.
- No API keys, tokens, real credentials, or private documents are staged or recommended for commit.

## README Shape

Use this structure unless the project has a better existing pattern:

```markdown
# Project Name

Short description.

## Features

- Feature 1
- Feature 2

## Setup

Commands to install dependencies.

## Configuration

Environment variables and where to get required keys.

## Run

Commands to start the app.

## Project Structure

Short directory tree.
```

## GitHub Safety Rules

Never commit `.env`, `.venv/`, `venv/`, `__pycache__/`, local databases, generated vector stores, or private uploaded data. If any of these are present, add or update `.gitignore` before recommending `git add`.
