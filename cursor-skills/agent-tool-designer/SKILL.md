---
name: agent-tool-designer
description: Design reliable tools/functions for AI agents, including names, schemas, docstrings, validation, errors, and return formats. Use when building LangChain tools, OpenAI function tools, MCP tools, agent actions, or any callable capability an AI agent can invoke.
---

# Agent Tool Designer

## Goal

Design agent tools that are easy for a model to choose correctly and safe for code to execute.

## Workflow

1. Define the tool's single responsibility.
2. Choose a short verb-based name that describes the action.
3. Write a description that tells the agent when to use the tool and when not to use it.
4. Define a minimal input schema with explicit types and required fields.
5. Validate inputs before side effects.
6. Return structured data instead of prose when downstream code will use the result.
7. Make errors actionable and safe to show to the user.

## Tool Design Checklist

- The tool does one thing.
- The name is specific: `search_documents`, `create_ticket`, `run_sql_query`.
- The description includes trigger scenarios.
- Inputs are typed and documented.
- Optional inputs have defaults.
- The tool does not silently perform destructive actions.
- Network, filesystem, database, and shell side effects are explicit.
- Return values are predictable.

## Good Tool Shape

```python
@tool
def search_documents(query: str, top_k: int = 5) -> list[dict]:
    """Search indexed documents for passages relevant to the user's question.

    Use when the user asks a question that requires information from uploaded
    documents. Do not use for general knowledge questions.
    """
```

## Return Format

Prefer:

```python
{
    "ok": True,
    "results": [...],
    "message": "Found 3 relevant passages."
}
```

Avoid returning only a formatted paragraph if code needs to inspect the result.

## Safety Rules

- Require confirmation for destructive actions.
- Do not put secrets in tool descriptions, logs, or return values.
- For tools that execute code or shell commands, constrain inputs and explain the allowed scope.
- For external APIs, handle rate limits and authentication failures clearly.
