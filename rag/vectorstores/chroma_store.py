"""Chroma 向量库封装。"""

from pathlib import Path

from langchain_chroma import Chroma

from app.config.settings import settings
from llm.embeddings.factory import get_embeddings


def get_vectorstore(collection_name: str = "default") -> Chroma:
    """获取或创建 Chroma 向量库实例。"""
    persist_dir = Path(settings.VECTORSTORE_PATH) / collection_name
    persist_dir.mkdir(parents=True, exist_ok=True)

    return Chroma(
        collection_name=collection_name,
        embedding_function=get_embeddings(),
        persist_directory=str(persist_dir),
    )
