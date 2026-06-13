"""基础对话 API — 最简单的 LLM 调用入口。"""

from fastapi import APIRouter

from app.models.schemas import ChatRequest, ChatResponse

router = APIRouter()


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    # TODO: 调用 llm/llms/factory.py 获取 LLM 并生成回复
    return ChatResponse(
        message="Hello! 请配置 OPENAI_API_KEY 并实现 LLM 调用逻辑。",
        model=request.model or "default",
    )
