# Cursor Skills

Набор пользовательских скиллов для [Cursor](https://cursor.com): инструкции, которые учат агента выполнять повторяемые задачи по вашим правилам.

## Что это

Скилл — это папка с файлом `SKILL.md`. В нём описано:

- когда агент должен применять скилл
- какой workflow следовать
- какие шаблоны и проверки использовать

## Скиллы в этой папке

| Скилл | Назначение |
|-------|------------|
| `github-project-polisher` | Подготовка проекта к публикации на GitHub |
| `commit-message-writer` | Написание понятных commit message |
| `readme-generator` | Создание и улучшение README |
| `git-publish-workflow` | Безопасный commit и push в GitHub |
| `agent-tool-designer` | Проектирование tools для AI-агентов |
| `prompt-improver` | Улучшение system prompts |
| `python-code-reviewer` | Ревью Python-кода |
| `pytest-test-writer` | Написание pytest-тестов |

## Как установить

Скопируйте нужные папки в личные скиллы Cursor:

```powershell
# пример для одного скилла
Copy-Item -Recurse "cursor-skills\readme-generator" "$env:USERPROFILE\.cursor\skills\"
```

Или скопируйте всю папку `cursor-skills` и перенесите отдельные скиллы по мере необходимости.

Личные скиллы:

```text
C:\Users\<username>\.cursor\skills\<skill-name>\SKILL.md
```

Проектные скиллы (только для текущего репозитория):

```text
.cursor\skills\<skill-name>\SKILL.md
```

Не создавайте скиллы в `~/.cursor/skills-cursor/` — это служебная папка Cursor.

## Как использовать

В чате Cursor напишите явный запрос и назовите скилл.

Примеры:

```text
Используй readme-generator и сделай README для cursor-skills
```

```text
Используй commit-message-writer для текущих изменений
```

```text
Используй git-publish-workflow и подготовь проект к push на GitHub
```

```text
Используй python-code-reviewer и проверь pdf-chatbot/src/chat.py
```

Агент прочитает `SKILL.md` и выполнит workflow из скилла.

## Как использовать readme-generator

Скилл `readme-generator` помогает агенту:

1. изучить структуру проекта
2. понять entrypoint, зависимости и переменные окружения
3. написать README с установкой, запуском и структурой папок
4. не добавлять выдуманные команды и секреты

Пример запроса:

```text
Используй readme-generator и создай README.md для папки cursor-skills
```

```text
Используй readme-generator и улучши README в pdf-chatbot
```

Что указать в запросе:

- для какой папки или проекта нужен README
- язык README (русский или английский)
- аудитория: портфолио, разработчик, команда

## Как использовать git-publish-workflow

Этот скилл не пушит автоматически. Он ведёт агента по безопасному процессу:

1. проверить `git status` и diff
2. найти секреты и лишние файлы
3. предложить commit message
4. выполнить commit только после вашей явной команды
5. выполнить push только после вашей явной команды

Пример:

```text
Используй git-publish-workflow, подготовь commit и предложи сообщение
```

```text
Используй git-publish-workflow и запушь изменения на GitHub
```

## Структура скилла

```text
skill-name/
└── SKILL.md
```

Минимальный формат:

```markdown
---
name: skill-name
description: What the skill does and when to use it.
---

# Skill Name

## Workflow
...
```

## Добавить свой скилл

1. Создайте папку `cursor-skills/my-skill/`
2. Добавьте `SKILL.md` с `name` и `description`
3. Опишите workflow, чеклист и примеры
4. Скопируйте скилл в `~/.cursor/skills/`
5. Проверьте в чате: `Используй my-skill и ...`
