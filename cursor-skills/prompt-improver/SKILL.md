---
name: prompt-improver
description: Improve prompts for AI applications by clarifying role, task, constraints, context, output format, examples, and refusal rules. Use when the user asks to rewrite a system prompt, improve LLM instructions, debug bad model outputs, or make an AI assistant more reliable.
---

# Prompt Improver

## Goal

Turn vague prompts into clear instructions that produce more predictable model behavior.

## Workflow

1. Identify the prompt's purpose and the model's role.
2. Separate durable instructions from user-provided context.
3. Add clear rules for scope, allowed sources, uncertainty, and refusal behavior.
4. Define the expected output format.
5. Add short examples only when the task benefits from them.
6. Remove contradictions, excessive politeness rules, and filler.
7. Preserve project-specific constraints from the existing code or user request.

## Prompt Structure

Use this shape for system prompts:

```text
You are [role].

Task:
- [primary task]

Rules:
- [constraint]
- [constraint]

Output:
- [format]
- [style]

Context:
{context}
```

## Quality Checklist

- The prompt says what to do, not just what to avoid.
- The prompt includes what to do when information is missing.
- The output format is explicit.
- The prompt does not ask the model to reveal hidden reasoning.
- The prompt does not include secrets or environment-specific credentials.
- The prompt is short enough to maintain.

## For RAG Prompts

Include these rules:

- Answer only from retrieved context.
- Say when the context does not contain the answer.
- Cite sources if source metadata is available.
- Do not invent pages, filenames, URLs, or facts.
- Use the user's language unless the user requests otherwise.

## Before and After

Weak:

```text
Answer the question using the document.
```

Better:

```text
You answer questions about the uploaded document.

Rules:
- Use only the provided context.
- If the answer is not in the context, say that the document does not contain the answer.
- Answer in the same language as the user.
- Keep the answer concise.

Context:
{context}
```
