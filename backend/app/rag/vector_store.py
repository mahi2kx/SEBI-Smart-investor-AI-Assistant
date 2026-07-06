"""
Builds and caches a FAISS vector store from the documents in app/rag/documents/.
Used by the compliance & market agents to ground answers (RAG).
"""

import os
from functools import lru_cache

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

from app.config import settings

DOCS_DIR = os.path.join(os.path.dirname(__file__), "documents")
INDEX_DIR = os.path.join(os.path.dirname(__file__), "faiss_index")


def _build_index() -> FAISS:
    loader = DirectoryLoader(DOCS_DIR, glob="**/*.txt", loader_cls=TextLoader)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=80)
    chunks = splitter.split_documents(docs)

    embeddings = OpenAIEmbeddings(
        model=settings.EMBEDDING_MODEL, openai_api_key=settings.OPENAI_API_KEY
    )
    store = FAISS.from_documents(chunks, embeddings)
    store.save_local(INDEX_DIR)
    return store


@lru_cache(maxsize=1)
def get_vector_store() -> FAISS:
    embeddings = OpenAIEmbeddings(
        model=settings.EMBEDDING_MODEL, openai_api_key=settings.OPENAI_API_KEY
    )
    if os.path.exists(INDEX_DIR):
        return FAISS.load_local(
            INDEX_DIR, embeddings, allow_dangerous_deserialization=True
        )
    return _build_index()


def retrieve_context(query: str, k: int = 4) -> str:
    store = get_vector_store()
    results = store.similarity_search(query, k=k)
    return "\n\n".join(f"- {r.page_content}" for r in results)
