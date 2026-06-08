---
name: commit-message-writer
description: Write clear Git commit messages from staged or unstaged changes. Use when the user asks for a commit message, first commit text, GitHub commit title, or help summarizing changes for git commit.
---

# Commit Message Writer

## Goal

Produce concise commit messages that explain the purpose of a change.

## Workflow

1. Inspect the changed files or ask for the diff if it is not available.
2. Identify the change type: add, fix, update, refactor, docs, test, chore, or remove.
3. Name the main user-visible or developer-visible outcome.
4. Keep the message accurate. Do not claim tests, deployment, or features that are not present.
5. Prefer one-line messages for small commits and a title plus body for larger commits.

## Style

Use imperative mood:

- Good: `Add Gemini-powered PDF chatbot`
- Good: `Fix PDF ingestion error handling`
- Good: `Update README setup instructions`
- Avoid: `Added files`
- Avoid: `changes`
- Avoid: `final version`

## Simple Format

```text
Add PDF chatbot with Gemini RAG
```

## Detailed Format

```text
Add PDF chatbot with Gemini RAG

Create a Streamlit app that indexes uploaded PDFs with Chroma and answers
questions using Gemini 2.5 Flash.
```

## Conventional Commit Option

Use Conventional Commits only when the repository already uses them or the user asks:

```text
feat: add Gemini-powered PDF chatbot
fix: handle empty PDF extraction
docs: update setup instructions
```

## Decision Rules

- Use `Add` for a new feature, app, module, or documentation page.
- Use `Fix` for a bug or broken behavior.
- Use `Update` for changing existing behavior or docs.
- Use `Refactor` when behavior should stay the same.
- Use `Docs` or `docs:` for documentation-only changes.
- Use `Chore` for maintenance that does not affect product behavior.
