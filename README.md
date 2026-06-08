# AISkills

Коллекция AI-проектов и Cursor Skills: эксперименты с агентами, RAG и инструкциями для Cursor.

## Что внутри

| Папка | Описание |
|-------|----------|
| `pdf-chatbot/` | Чат-бот по PDF на LangChain + Gemini 2.5 Flash + Streamlit |
| `cursor-skills/` | Пользовательские скиллы для Cursor Agent |

## Проекты

### pdf-chatbot

RAG-приложение: загрузите PDF, задайте вопрос, получите ответ по содержимому документа.

Быстрый старт:

```powershell
cd pdf-chatbot
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
streamlit run app.py
```

Подробнее: [pdf-chatbot/README.md](pdf-chatbot/README.md)

### cursor-skills

Набор скиллов для Cursor: README, commit messages, code review, pytest, prompts, tools и безопасный git workflow.

Подробнее: [cursor-skills/README.md](cursor-skills/README.md)

## Как использовать Cursor Skills

1. Скопируйте нужный скилл в `C:\Users\<username>\.cursor\skills\`
2. В чате Cursor напишите, например:

```text
Используй readme-generator и сделай README для pdf-chatbot
```

```text
Используй git-publish-workflow и подготовь проект к push на GitHub
```

## Пример: создать README через readme-generator

Запрос в Cursor:

```text
Используй readme-generator и создай README.md для корня репозитория Skills
```

Агент по скиллу:

- изучит структуру папок
- опишет назначение проектов
- добавит команды установки и запуска
- укажет, где лежат скиллы и как их подключать

## Публикация на GitHub

Перед commit и push проверьте, что не попадут в репозиторий:

- `.env` и API-ключи
- `.venv/`, `venv/`, `__pycache__/`
- `chroma_db/`, приватные PDF и локальные данные

Для безопасной публикации используйте скилл `git-publish-workflow`:

```text
Используй git-publish-workflow, проверь репозиторий и предложи commit message
```

Commit и push выполняются только после вашей явной команды.

## Структура репозитория

```text
Skills/
├── README.md
├── pdf-chatbot/
│   ├── app.py
│   ├── requirements.txt
│   └── src/
└── cursor-skills/
    ├── README.md
    ├── readme-generator/
    ├── git-publish-workflow/
    └── ...
```
