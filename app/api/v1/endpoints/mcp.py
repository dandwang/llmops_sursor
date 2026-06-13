"""MCP (Model Context Protocol) 相关 API — 连接 MCP Server、调用外部工具。"""

from fastapi import APIRouter

from app.models.schemas import MCPCallRequest, MCPCallResponse

router = APIRouter()


@router.get("/tools")
async def list_mcp_tools():
    # TODO: 调用 mcp/clients/ 获取已连接 MCP Server 的工具列表
    return {"tools": []}


@router.post("/call", response_model=MCPCallResponse)
async def call_mcp_tool(request: MCPCallRequest):
    # TODO: 调用 mcp/clients/ 执行 MCP 工具
    return MCPCallResponse(
        tool_name=request.tool_name,
        result="待实现 MCP 工具调用",
    )
