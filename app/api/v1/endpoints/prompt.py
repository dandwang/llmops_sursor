"""Prompt 工程相关 API — 模板渲染、Few-shot、Prompt 链等。"""

from fastapi import APIRouter

from app.models.schemas import PromptRequest, PromptResponse

router = APIRouter()


@router.post("/render", response_model=PromptResponse)
async def render_prompt(request: PromptRequest):
    # TODO: 调用 llm/prompts/ 下的模板引擎渲染 Prompt
    return PromptResponse(
        rendered_prompt=f"[template={request.template_name}] {request.variables}",
    )
