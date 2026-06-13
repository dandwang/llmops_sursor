"""基础 LLM Chain 示例 — 后续在此扩展各种 Chain 组合。"""

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from llm.llms.factory import get_chat_model


def create_basic_qa_chain():
    """最简单的  Prompt → LLM → OutputParser 链。"""
    prompt = ChatPromptTemplate.from_messages([
        ("system", "你是一个有帮助的 AI 助手。"),
        ("human", "{question}"),
    ])
    llm = get_chat_model()
    return prompt | llm | StrOutputParser()
