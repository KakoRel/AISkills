from pathlib import Path

from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.config import (
    CHROMA_DIR,
    CHUNK_OVERLAP,
    CHUNK_SIZE,
    GEMINI_API_KEY,
    GEMINI_EMBEDDING_MODEL,
)


def _get_embeddings() -> GoogleGenerativeAIEmbeddings:
    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY не задан. Скопируйте .env.example в .env и укажите ключ Google AI."
        )
    return GoogleGenerativeAIEmbeddings(
        model=GEMINI_EMBEDDING_MODEL,
        google_api_key=GEMINI_API_KEY,
    )


def load_pdf(pdf_path: Path) -> list:
    loader = PyPDFLoader(str(pdf_path))
    return loader.load()


def split_documents(documents: list) -> list:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    return splitter.split_documents(documents)


def ingest_pdf(pdf_path: Path, collection_name: str) -> int:
    """Load PDF, chunk it, and store embeddings in Chroma. Returns chunk count."""
    documents = load_pdf(pdf_path)
    chunks = split_documents(documents)

    if not chunks:
        raise ValueError(f"PDF пустой или не удалось извлечь текст: {pdf_path.name}")

    embeddings = _get_embeddings()
    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=collection_name,
        persist_directory=str(CHROMA_DIR),
    )
    return len(chunks)


def get_vectorstore(collection_name: str) -> Chroma:
    embeddings = _get_embeddings()
    return Chroma(
        collection_name=collection_name,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR),
    )


def delete_collection(collection_name: str) -> None:
    if not CHROMA_DIR.exists():
        return
    try:
        store = get_vectorstore(collection_name)
        store.delete_collection()
    except Exception:
        pass


def collection_exists(collection_name: str) -> bool:
    if not CHROMA_DIR.exists():
        return False
    try:
        store = get_vectorstore(collection_name)
        return store._collection.count() > 0
    except Exception:
        return False
