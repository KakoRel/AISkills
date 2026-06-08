# PDF Chatbot (LangChain + RAG)

<p align="center">
  <img width="953" height="858" alt="image" src="https://github.com/user-attachments/assets/d3645f40-e57b-477b-8bbf-b7003825d104" />
</p>

Чат-бот, который отвечает на вопросы по загруженному PDF-документу.

## Как это работает

1. PDF разбивается на фрагменты (chunks)
2. Каждый фрагмент превращается в эмбеддинг (Google Gemini)
3. Эмбеддинги сохраняются в локальную векторную БД (Chroma)
4. На вопрос пользователя ищутся релевантные фрагменты → Gemini 2.5 Flash формирует ответ

## Быстрый старт

```bash
cd pdf-chatbot
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
copy .env.example .env        # укажите GEMINI_API_KEY
streamlit run app.py
```

Откройте в браузере адрес из терминала (обычно http://localhost:8501), загрузите PDF и задавайте вопросы.

Ключ можно получить в [Google AI Studio](https://aistudio.google.com/apikey).

## Переменные окружения

| Переменная | По умолчанию | Описание |
|------------|--------------|----------|
| `GEMINI_API_KEY` | — | API-ключ Google AI (обязательно) |
| `GOOGLE_API_KEY` | — | Альтернативное имя для того же ключа |
| `GEMINI_MODEL` | `gemini-2.5-flash` | Модель для ответов |
| `GEMINI_EMBEDDING_MODEL` | `gemini-embedding-2-preview` | Модель для эмбеддингов |

## Структура проекта

```
pdf-chatbot/
├── app.py              # Streamlit UI
├── src/
│   ├── config.py       # настройки
│   ├── ingest.py       # загрузка и индексация PDF
│   └── chat.py         # RAG-цепочка
├── data/               # загруженные PDF
└── chroma_db/          # векторное хранилище (создаётся автоматически)
```
