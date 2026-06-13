"""Agent 相关 API — 工具调用、多步推理、LangGraph 工作流。"""

from fastapi import APIRouter

from app.models.schemas import AgentRequest, AgentResponse

router = APIRouter()


@router.post("/run", response_model=AgentResponse)
async def run_agent(request: AgentRequest):
    # TODO: 调用 agents/executors/ 或 agents/graphs/ 运行 Agent
    return AgentResponse(
        result="待实现 Agent 执行逻辑",
        steps=[],
    )
