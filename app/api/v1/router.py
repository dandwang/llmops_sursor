"""API v1 路由聚合。"""

from fastapi import APIRouter

from app.api.v1.endpoints import agent, chat, mcp, prompt, rag

api_router = APIRouter()

api_router.include_router(chat.router, prefix="/chat", tags=["Chat"])
api_router.include_router(prompt.router, prefix="/prompt", tags=["Prompt"])
api_router.include_router(rag.router, prefix="/rag", tags=["RAG"])
api_router.include_router(agent.router, prefix="/agent", tags=["Agent"])
api_router.include_router(mcp.router, prefix="/mcp", tags=["MCP"])
