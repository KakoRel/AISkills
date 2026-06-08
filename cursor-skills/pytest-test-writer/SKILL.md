---
name: pytest-test-writer
description: Write focused pytest tests for Python code, including fixtures, parametrization, mocks, edge cases, and regression tests. Use when the user asks to add tests, improve test coverage, write pytest cases, or reproduce a Python bug with a test.
---

# Pytest Test Writer

## Goal

Add tests that protect real behavior without making the test suite brittle.

## Workflow

1. Read the code under test and nearby existing tests.
2. Follow the repository's current test layout and naming conventions.
3. Identify the behavior that matters: inputs, outputs, side effects, errors, and integrations.
4. Start with the smallest useful tests.
5. Use fixtures for shared setup and parametrization for repeated cases.
6. Mock external services, network calls, API keys, filesystem writes, and slow operations when appropriate.
7. Run the relevant test command if available.

## Test Checklist

- Happy path is covered.
- Important edge cases are covered.
- Expected exceptions are asserted.
- External services are not called in unit tests.
- Tests are deterministic and do not depend on local secrets.
- Temporary files use `tmp_path`.
- Monkeypatching uses `monkeypatch` or `unittest.mock`.
- Parametrized tests stay readable.

## Arrange Act Assert

Prefer this shape:

```python
def test_builds_collection_name_for_pdf():
    # Arrange
    filename = "manual.pdf"

    # Act
    result = build_collection_name(filename)

    # Assert
    assert result.startswith("pdf_")
```

Use comments only when they improve readability.

## Common Patterns

Temporary files:

```python
def test_loads_file(tmp_path):
    file_path = tmp_path / "example.txt"
    file_path.write_text("hello", encoding="utf-8")

    assert load_text(file_path) == "hello"
```

Expected errors:

```python
def test_requires_api_key(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    with pytest.raises(ValueError, match="GEMINI_API_KEY"):
        build_client()
```

Parametrization:

```python
@pytest.mark.parametrize("value, expected", [("a.pdf", True), ("a.txt", False)])
def test_detects_pdf(value, expected):
    assert is_pdf(value) is expected
```

## Avoid

- Do not test implementation details that can change without breaking behavior.
- Do not call paid LLM APIs in unit tests.
- Do not require real `.env` files.
- Do not write one huge test for many unrelated behaviors.
