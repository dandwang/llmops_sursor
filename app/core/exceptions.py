"""自定义异常。"""


class AppError(Exception):
    """应用基础异常。"""

    def __init__(self, message: str, code: str = "APP_ERROR"):
        self.message = message
        self.code = code
        super().__init__(message)


class LLMError(AppError):
    def __init__(self, message: str):
        super().__init__(message, code="LLM_ERROR")


class RAGError(AppError):
    def __init__(self, message: str):
        super().__init__(message, code="RAG_ERROR")


class AgentError(AppError):
    def __init__(self, message: str):
        super().__init__(message, code="AGENT_ERROR")
