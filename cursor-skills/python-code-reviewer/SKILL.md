---
name: python-code-reviewer
description: Review Python code for correctness, maintainability, typing, error handling, security, dependency use, and test coverage. Use when the user asks for a Python code review, PR review, bug risk assessment, or feedback on Python changes.
---

# Python Code Reviewer

## Goal

Find meaningful issues in Python changes before they are merged or published.

## Review Priorities

1. Correctness bugs and broken edge cases.
2. Security issues, secrets, unsafe input handling, and dangerous execution.
3. Data loss, destructive operations, and unexpected side effects.
4. Missing or weak error handling around IO, network, databases, and external APIs.
5. Test gaps for changed behavior.
6. Maintainability issues that will cause real future cost.

## Workflow

1. Inspect the changed files and related call sites.
2. Understand the intended behavior before judging style.
3. Look for bugs first, then tests, then maintainability.
4. Keep findings concrete and tied to code locations.
5. Do not list generic best practices unless they apply to the code.
6. If no issues are found, say so and mention residual test risk.

## Python Checklist

- Functions have clear inputs and outputs.
- Exceptions are handled where recovery or user-friendly errors matter.
- File paths use `pathlib` or project conventions.
- Dependencies match imports.
- Environment variables are documented and not hardcoded.
- Mutable defaults are avoided.
- Time, timezone, encoding, and locale assumptions are explicit when relevant.
- Type hints help readability without overcomplicating code.
- Tests cover happy path and likely failure modes.

## Review Output

Start with findings, ordered by severity:

```markdown
## Findings

- High: Description of bug and impact in `path/to/file.py`.
- Medium: Description of risk in `path/to/file.py`.

## Questions

- Clarifying question if needed.

## Summary

Brief overall assessment.
```

## Avoid

- Do not praise before findings.
- Do not rewrite code unless the user asks.
- Do not focus on formatting if a formatter can handle it.
- Do not request broad refactors for small, safe changes.
