import hashlib
from pathlib import Path

import streamlit as st

from src.chat import ask
from src.config import DATA_DIR, GEMINI_API_KEY
from src.ingest import delete_collection, ingest_pdf

st.set_page_config(page_title="PDF Chatbot", page_icon="📄", layout="centered")

st.title("📄 Чат-бот по PDF")
st.caption("Загрузите PDF и задавайте вопросы по его содержимому (Gemini 2.5 Flash + RAG)")


def _collection_name(filename: str) -> str:
    digest = hashlib.md5(filename.encode()).hexdigest()[:12]
    safe = "".join(c if c.isalnum() else "_" for c in Path(filename).stem)[:40]
    return f"pdf_{safe}_{digest}"


def _save_upload(uploaded_file) -> Path:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    dest = DATA_DIR / uploaded_file.name
    with open(dest, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return dest


if not GEMINI_API_KEY:
    st.error(
        "Не задан `GEMINI_API_KEY`. Скопируйте `.env.example` в `.env` и укажите ключ Google AI."
    )
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []
if "collection" not in st.session_state:
    st.session_state.collection = None
if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = None

uploaded = st.file_uploader("Загрузите PDF", type=["pdf"])

if uploaded:
    collection = _collection_name(uploaded.name)

    if st.session_state.collection != collection:
        st.session_state.messages = []
        st.session_state.collection = collection
        st.session_state.pdf_name = uploaded.name

        with st.spinner("Индексирую PDF…"):
            pdf_path = _save_upload(uploaded)
            delete_collection(collection)
            chunk_count = ingest_pdf(pdf_path, collection)
        st.success(f"Готово: `{uploaded.name}` — {chunk_count} фрагментов в индексе.")

elif st.session_state.pdf_name:
    st.info(f"Текущий документ: **{st.session_state.pdf_name}**")
else:
    st.info("Загрузите PDF-файл, чтобы начать диалог.")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Источники"):
                for src in msg["sources"]:
                    st.write(f"- {src['source']}, стр. {src['page']}")

if prompt := st.chat_input("Ваш вопрос по документу…"):
    if not st.session_state.collection:
        st.warning("Сначала загрузите PDF.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Думаю…"):
            try:
                result = ask(st.session_state.collection, prompt)
                st.markdown(result["answer"])
                if result["sources"]:
                    with st.expander("Источники"):
                        for src in result["sources"]:
                            st.write(f"- {src['source']}, стр. {src['page']}")
            except Exception as exc:
                result = {"answer": f"Ошибка: {exc}", "sources": []}
                st.error(result["answer"])

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": result["answer"],
            "sources": result.get("sources", []),
        }
    )
