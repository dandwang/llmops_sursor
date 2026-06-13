"""Prompt 模板构建器 — 加载、渲染、组合 Prompt 模板。"""

from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate, PromptTemplate

TEMPLATES_DIR = Path(__file__).parent / "templates"


def load_prompt_template(name: str) -> PromptTemplate:
    """从 templates/ 目录加载 .txt 模板文件。"""
    path = TEMPLATES_DIR / f"{name}.txt"
    if not path.exists():
        raise FileNotFoundError(f"Prompt 模板不存在: {path}")
    return PromptTemplate.from_file(str(path))


def build_chat_prompt(system: str, human: str) -> ChatPromptTemplate:
    """构建 Chat 格式的 Prompt。"""
    return ChatPromptTemplate.from_messages([
        ("system", system),
        ("human", human),
    ])
