"""Embedding 工厂 — 创建文本嵌入模型。"""

from functools import lru_cache

from langchain_openai import OpenAIEmbeddings

from app.config.settings import settings


@lru_cache
def get_embeddings() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(
        model=settings.EMBEDDING_MODEL,
        api_key=settings.OPENAI_API_KEY,
        base_url=settings.OPENAI_API_BASE,
    )
