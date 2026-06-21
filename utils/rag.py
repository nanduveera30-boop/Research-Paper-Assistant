import os

from langchain_community.vectorstores import FAISS
from langchain_ollama import ChatOllama, OllamaEmbeddings

from utils.prompts import QA_PROMPT

EMBEDDING_MODEL = "nomic-embed-text"
CACHE_DIR = "vectorstore"


def _build_cache_dir(cache_key: str) -> str:
    return os.path.join(CACHE_DIR, cache_key)


def _ensure_cache_dir():
    os.makedirs(CACHE_DIR, exist_ok=True)


def create_vectorstore(*args, **kwargs):
    cache_key = None
    if len(args) == 1:
        chunks = args[0]
    elif len(args) == 2:
        chunks, cache_key = args
    else:
        raise TypeError(
            f"create_vectorstore() takes 1 or 2 positional arguments but {len(args)} were given"
        )

    if "cache_key" in kwargs:
        cache_key = kwargs.get("cache_key")

    _ensure_cache_dir()
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)

    if cache_key:
        cache_path = _build_cache_dir(cache_key)
        if os.path.isdir(cache_path):
            try:
                return FAISS.load_local(cache_path, embeddings)
            except Exception:
                pass

    vectorstore = FAISS.from_documents(chunks, embeddings)

    if cache_key:
        cache_path = _build_cache_dir(cache_key)
        os.makedirs(cache_path, exist_ok=True)
        vectorstore.save_local(cache_path)

    return vectorstore


def get_answer(vectorstore, question):
    docs = vectorstore.similarity_search(question, k=4)

    context = "\n\n".join(
        [
            f"Source: {doc.metadata.get('source', 'unknown')}\n{doc.page_content}"
            for doc in docs
        ]
    )

    llm = ChatOllama(model="llama3")

    prompt = QA_PROMPT.format(context=context, question=question)

    response = llm.invoke(prompt)
    content = response.content
    if isinstance(content, str):
        return content.strip()
    return str(content).strip()
