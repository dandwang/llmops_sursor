"""FastAPI 依赖注入：LLM 实例、向量库、Agent 等共享资源。"""

from functools import lru_cache

from app.config.settings import settings


@lru_cache
def get_settings():
    return settings
