"""API 请求 / 响应 Schema 定义。"""

from pydantic import BaseModel, Field


# ── Chat ──────────────────────────────────────────────
class ChatRequest(BaseModel):
    message: str
    model: str | None = None
    temperature: float = Field(default=0.7, ge=0, le=2)


class ChatResponse(BaseModel):
    message: str
    model: str


# ── Prompt ────────────────────────────────────────────
class PromptRequest(BaseModel):
    template_name: str
    variables: dict[str, str] = {}


class PromptResponse(BaseModel):
    rendered_prompt: str


# ── RAG ───────────────────────────────────────────────
class RAGQueryRequest(BaseModel):
    question: str
    top_k: int = Field(default=4, ge=1, le=20)


class RAGSource(BaseModel):
    content: str
    metadata: dict = {}


class RAGQueryResponse(BaseModel):
    answer: str
    sources: list[RAGSource] = []


# ── Agent ─────────────────────────────────────────────
class AgentRequest(BaseModel):
    task: str
    max_steps: int = Field(default=10, ge=1, le=50)


class AgentStep(BaseModel):
    action: str
    observation: str


class AgentResponse(BaseModel):
    result: str
    steps: list[AgentStep] = []


# ── MCP ───────────────────────────────────────────────
class MCPCallRequest(BaseModel):
    tool_name: str
    arguments: dict = {}


class MCPCallResponse(BaseModel):
    tool_name: str
    result: str
