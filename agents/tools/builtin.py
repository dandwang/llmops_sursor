"""示例 Agent 工具 — 后续在此添加更多自定义 Tool。"""

from langchain_core.tools import tool


@tool
def calculator(expression: str) -> str:
    """计算数学表达式，例如 '2 + 3 * 4'。"""
    try:
        result = eval(expression)  # noqa: S307 — 学习示例，生产环境请用 safe eval
        return str(result)
    except Exception as e:
        return f"计算错误: {e}"


@tool
def get_current_time() -> str:
    """获取当前时间。"""
    from datetime import datetime

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
