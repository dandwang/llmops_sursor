"""LLM 工厂 — 根据配置创建 ChatOpenAI 等模型实例。"""

from functools import lru_cache

from langchain_openai import ChatOpenAI

from app.config.settings import settings


@lru_cache
def get_chat_model(temperature: float = 0.7) -> ChatOpenAI:
    """获取 Chat 模型实例（单例缓存）。"""
    return ChatOpenAI(
        model=settings.OPENAI_MODEL,
        api_key=settings.OPENAI_API_KEY,
        base_url=settings.OPENAI_API_BASE,
        temperature=temperature,
    )
