from pathlib import Path

from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from src.config import GEMINI_API_KEY, GEMINI_MODEL, TOP_K
from src.ingest import get_vectorstore

SYSTEM_PROMPT = """Ты помощник, который отвечает на вопросы по загруженному PDF-документу.

Правила:
- Отвечай только на основе предоставленного контекста.
- Если в контексте нет ответа, честно скажи: «В документе нет информации по этому вопросу».
- Отвечай на том же языке, на котором задан вопрос.
- Будь кратким и по делу.

Контекст из документа:
{context}
"""

USER_PROMPT = "{input}"


def build_rag_chain(collection_name: str):
    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY не задан. Скопируйте .env.example в .env и укажите ключ Google AI."
        )

    vectorstore = get_vectorstore(collection_name)
    retriever = vectorstore.as_retriever(search_kwargs={"k": TOP_K})

    llm = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=GEMINI_API_KEY,
        temperature=0,
    )

    prompt = ChatPromptTemplate.from_messages(
        [("system", SYSTEM_PROMPT), ("human", USER_PROMPT)]
    )

    document_chain = create_stuff_documents_chain(llm, prompt)
    return create_retrieval_chain(retriever, document_chain)


def ask(collection_name: str, question: str) -> dict:
    chain = build_rag_chain(collection_name)
    result = chain.invoke({"input": question})
    return {
        "answer": result["answer"],
        "sources": _unique_sources(result.get("context", [])),
    }


def _unique_sources(documents: list) -> list[dict]:
    seen = set()
    sources = []
    for doc in documents:
        page = doc.metadata.get("page", 0)
        source = doc.metadata.get("source", "unknown")
        key = (source, page)
        if key in seen:
            continue
        seen.add(key)
        name = Path(source).name if source != "unknown" else "?"
        sources.append({"page": page + 1, "source": name})
    return sources
